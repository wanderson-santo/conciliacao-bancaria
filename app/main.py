from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.api.conciliation import router as conciliation_router
from app.api.stats import router as stats_router

from app.core.database import engine, Base
from app.core import models

# Cria as tabelas no PostgreSQL se elas não existirem
Base.metadata.create_all(bind=engine)

# Instanciando a aplicação FastAPI com metadados para a documentação automática
app = FastAPI(
    title="API de Conciliação Bancária",
    description="API inteligente para " \
    "cruzamento de extratos bancários" \
    " e razões contábeis," \
    " com suporte a LLM.",
    version="1.0.0",
)

app.include_router(conciliation_router)
app.include_router(stats_router) # <--- Conectando a nova rota


@app.get("/health", summary="Health Check do Sistema", tags=["Sistema"])
async def health_check():
    """
    Endpoint simples para verificar se o servidor está ativo e respondendo.
    Utilizado por balanceadores de carga e monitoramento.
    """
    return JSONResponse(
        content={
            "status": "online",
            "message": "Servidor de Conciliação rodando com sucesso!",
        },
        status_code=200,
    )
