import os
from celery import Celery

# Instanciamos o Celery apontando para o Redis e INCLUINDO o arquivo de tasks

REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")

celery_app = Celery(
    "conciliacao_worker",
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=['app.workers.tasks']  # <--- A mágica acontece aqui!
)

# Configurações opcionais para otimização
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="America/Sao_Paulo",
    enable_utc=True,
)