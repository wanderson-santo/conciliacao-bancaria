from fastapi import APIRouter, File, UploadFile, HTTPException, Form
from fastapi.responses import StreamingResponse
from app.core.schemas import UploadResponse, TaskStatusResponse
import pandas as pd

from app.services.file_parser import parse_excel_or_csv, validate_columns
from app.services.exporter import export_to_excel_buffer


# Importando o Celery e a nossa Tarefa
from app.workers.celery_app import celery_app
from app.workers.tasks import processar_conciliacao

router = APIRouter(
    prefix="/api/v1/conciliation",
    tags=["Conciliação"]
)

@router.post("/upload", summary="Envia planilhas para conciliação em background", response_model=UploadResponse)
async def upload_files(
    extrato: UploadFile = File(..., description="Arquivo de Extrato Bancário (.xlsx ou .csv)"),
    razao: UploadFile = File(..., description="Arquivo de Razão Contábil (.xlsx ou .csv)"),
    api_key: str = Form(None, description="Sua Chave API do Google Gemini (Opcional)")
):
    # 1. Validação de extensão
    extensoes_validas = ('.xlsx', '.csv')
    if not extrato.filename.endswith(extensoes_validas) or not razao.filename.endswith(extensoes_validas):
        raise HTTPException(status_code=400, detail="Os arquivos devem ser .xlsx ou .csv")

    # 2. Conversão para Pandas DataFrame
    df_extrato = await parse_excel_or_csv(extrato)
    df_razao = await parse_excel_or_csv(razao)

    # 3. Validação de Schema
    validate_columns(df_extrato, ["Data", "Valor"], "Extrato")
    validate_columns(df_razao, ["Data Lancto", "Valor"], "Razão")

    # 4. Preparar dados para o Celery (Transformar em JSON limpo para não quebrar a fila)
    df_extrato_limpo = df_extrato.fillna("").astype(str)
    df_razao_limpo = df_razao.fillna("").astype(str)

    extrato_data = df_extrato_limpo.to_dict(orient="records")
    razao_data = df_razao_limpo.to_dict(orient="records")

    # 5. Despachar a tarefa assíncrona passando também a api_key recebida no Form
    task = processar_conciliacao.delay(extrato_data, razao_data, api_key)

    return {
        "message": "Arquivos recebidos. Conciliação enviada para processamento.",
        "task_id": task.id,
        "status": "processing"
    }

@router.get("/status/{task_id}", summary="Consulta o status do processamento", response_model=TaskStatusResponse)
async def check_status(task_id: str):
    """Verifica se o Celery já terminou de processar a conciliação."""
    task = celery_app.AsyncResult(task_id)
    
    if task.state == 'PENDING' or task.state == 'STARTED':
        return {"task_id": task_id, "status": "processing"}
    elif task.state == 'SUCCESS':
        return {
            "task_id": task_id, 
            "status": "completed",
            "download_url": f"/api/v1/conciliation/download/{task_id}"
        }
    elif task.state == 'FAILURE':
        return {"task_id": task_id, "status": "failed", "error": str(task.info)}
    else:
        return {"task_id": task_id, "status": task.state}

@router.get("/download/{task_id}", summary="Baixa o resultado da conciliação")
async def download_result(task_id: str):
    """Se o status for SUCCESS, reconstrói o Excel com o resultado e faz o download."""
    task = celery_app.AsyncResult(task_id)
    
    if task.state != 'SUCCESS':
        raise HTTPException(status_code=400, detail="Arquivo ainda não está pronto ou falhou.")
    
    resultados_json = task.result
    
    # Reconstrói os DataFrames a partir do JSON recebido do Celery
    resultados_df = {
        "conciliados": pd.DataFrame(resultados_json["conciliados"]),
        "razao_pendentes": pd.DataFrame(resultados_json["razao_pendentes"]),
        "extrato_pendentes": pd.DataFrame(resultados_json["extrato_pendentes"]),
        "llm_report": resultados_json.get("llm_report") # Garante que repassamos o relatório para o gerador de Excel
    }
    
    # Gera o Excel em memória
    excel_buffer = export_to_excel_buffer(resultados_df)
    
    return StreamingResponse(
        excel_buffer,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f"attachment; filename=resultado_{task_id}.xlsx"}
    )