from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.schemas import SummaryResponse

from app.core.database import get_db
from app.core.models import ConciliationJob

router = APIRouter(
    prefix="/api/v1/stats",
    tags=["Estatísticas BI"]
)

@router.get("/summary", summary="Resumo de métricas para o Dashboard de BI", response_model=SummaryResponse)
def get_summary(db: Session = Depends(get_db)):
    """
    Retorna os dados agregados de todo o histórico de conciliações
    para alimentar gráficos e painéis de Business Intelligence.
    """
    total_jobs = db.query(ConciliationJob).count()
    sucessos = db.query(ConciliationJob).filter(ConciliationJob.status == "completed").count()

    # Somatórios de linhas usando o banco de dados
    linhas_extrato = db.query(func.sum(ConciliationJob.total_linhas_extrato)).scalar() or 0
    linhas_razao = db.query(func.sum(ConciliationJob.total_linhas_razao)).scalar() or 0
    conciliados = db.query(func.sum(ConciliationJob.qtd_conciliados)).scalar() or 0
    pendentes_extrato = db.query(func.sum(ConciliationJob.qtd_pendencias_extrato)).scalar() or 0
    pendentes_razao = db.query(func.sum(ConciliationJob.qtd_pendencias_razao)).scalar() or 0

    # Evitar divisão por zero
    total_linhas_lidas = linhas_extrato + linhas_razao
    taxa_sucesso = 0
    if total_linhas_lidas > 0:
        # Simplificação: comparando conciliações vs pendências gerais
        taxa_sucesso = (conciliados / (conciliados + pendentes_extrato + pendentes_razao)) * 100

    return {
        "visao_geral": {
            "total_arquivos_processados": total_jobs,
            "processamentos_com_sucesso": sucessos,
            "taxa_sucesso_algoritmo": f"{round(taxa_sucesso, 2)}%"
        },
        "volume_dados": {
            "total_linhas_lidas": total_linhas_lidas,
            "total_linhas_conciliadas": conciliados,
            "total_pendencias_extrato": pendentes_extrato,
            "total_pendencias_razao": pendentes_razao
        }
    }