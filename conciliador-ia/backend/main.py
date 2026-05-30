from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # Adicione este import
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

# --- ADICIONE ESTE BLOCO LOGO ABAIXO DO app = FastAPI() ---
app.add_middleware(
    CORSMiddleware,
    # Libera o acesso para o seu Vite rodando no localhost
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], 
    allow_credentials=True,
    allow_methods=["*"], # Libera GET, POST, PUT, DELETE, etc
    allow_headers=["*"], # Libera o envio de arquivos e chaves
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
