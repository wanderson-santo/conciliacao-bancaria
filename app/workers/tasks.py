import pandas as pd
from celery.utils.log import get_task_logger

from app.workers.celery_app import celery_app
from app.core.engine import preparar_dados, executar_conciliacao
from app.core.database import SessionLocal
from app.core.models import ConciliationJob
from app.services.llm_agent import gerar_relatorio_ia # <--- Importação Nova

logger = get_task_logger(__name__)

@celery_app.task(bind=True, name="processar_conciliacao")
def processar_conciliacao(self, extrato_data: list[dict], razao_data: list[dict], api_key: str = None):
    logger.info("Iniciando tarefa de conciliação...")
    db = SessionLocal()

    try:
        # 1. Reconstruir os DataFrames
        df_extrato = pd.DataFrame(extrato_data)
        df_razao = pd.DataFrame(razao_data)

        # 2. Executar o motor
        df_ext_prep, df_raz_prep, indice_valor = preparar_dados(df_extrato, df_razao)
        resultados_dict = executar_conciliacao(df_ext_prep, df_raz_prep, indice_valor)

        # 3. Chamar a Inteligência Artificial (Se a chave foi fornecida)
        relatorio_ia = None
        if api_key:
            logger.info("Chave de API detectada. Solicitando análise do Gemini...")
            relatorio_ia = gerar_relatorio_ia(
                resultados_dict["extrato_pendentes"], 
                resultados_dict["razao_pendentes"], 
                api_key
            )

        # 4. Salvar as métricas e o texto da IA no PostgreSQL
        novo_job = ConciliationJob(
            id=self.request.id,
            status="completed",
            total_linhas_extrato=len(df_extrato),
            total_linhas_razao=len(df_razao),
            qtd_conciliados=len(resultados_dict["conciliados"]),
            qtd_pendencias_extrato=len(resultados_dict["extrato_pendentes"]),
            qtd_pendencias_razao=len(resultados_dict["razao_pendentes"]),
            llm_report=relatorio_ia # <--- Salvando no banco!
        )
        db.add(novo_job)
        db.commit()

        # 5. Serializar resultados (Agora enviamos o relatório junto)
        resultados_serializados = {
            "conciliados": resultados_dict["conciliados"].to_dict(orient="records"),
            "razao_pendentes": resultados_dict["razao_pendentes"].to_dict(orient="records"),
            "extrato_pendentes": resultados_dict["extrato_pendentes"].to_dict(orient="records"),
            "llm_report": relatorio_ia # <--- Enviando de volta para a API
        }

        logger.info("Conciliação finalizada e salva no banco com sucesso.")
        return resultados_serializados

    except Exception as e:
        db.rollback()
        erro_job = ConciliationJob(id=self.request.id, status="failed")
        db.merge(erro_job)
        db.commit()
        logger.error(f"Erro na conciliação: {str(e)}")
        raise e
    finally:
        db.close()