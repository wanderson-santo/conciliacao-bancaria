from sqlalchemy import Column, String, Integer, Float, DateTime
from datetime import datetime
from app.core.database import Base

class ConciliationJob(Base):
    __tablename__ = "conciliation_jobs"

    id = Column(String, primary_key=True, index=True) # Será o task_id do Celery
    status = Column(String, default="processing")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Métricas para o BI
    total_linhas_extrato = Column(Integer, nullable=True)
    total_linhas_razao = Column(Integer, nullable=True)
    qtd_conciliados = Column(Integer, nullable=True)
    qtd_pendencias_extrato = Column(Integer, nullable=True)
    qtd_pendencias_razao = Column(Integer, nullable=True)
    
    # Textos da Inteligência Artificial (Preencheremos na próxima etapa)
    llm_report = Column(String, nullable=True)