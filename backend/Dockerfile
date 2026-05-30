FROM python:3.13-slim

# Define variáveis de ambiente para o Python e Poetry
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    POETRY_VERSION=2.1.1 \
    POETRY_VIRTUALENVS_CREATE=false

WORKDIR /app

# Instala ferramentas do sistema necessárias
RUN apt-get update && apt-get install -y curl libpq-dev gcc && rm -rf /var/lib/apt/lists/*

# Instala o Poetry
RUN pip install "poetry==$POETRY_VERSION"

# Copia APENAS a receita (ignora o lock da sua máquina)
COPY pyproject.toml ./

# O Docker cria o próprio lock compatível e já instala tudo
RUN poetry lock && poetry install --no-root --no-interaction --no-ansi

# Copia todo o restante do código
COPY . .

EXPOSE 8000

# O comando padrão iniciará a API (pode ser sobrescrito pelo docker-compose)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]