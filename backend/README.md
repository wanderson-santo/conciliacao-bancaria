---

# API Inteligente de Conciliação Bancária 🚀

Uma solução moderna, assíncrona e altamente escalável projetada para automatizar o cruzamento de extratos bancários e razões contábeis. O sistema combina a velocidade de processamento vetorizado em memória com a inteligência analítica de Modelos de Linguagem de Grande Porte (LLM - Google Gemini) para interpretar pendências financeiras.

---

## 📌 Resumo do Trabalho Desenvolvido

O projeto evoluiu de um script local sequencial para uma arquitetura robusta de microsserviços dividida em camadas especialistas:

1. **Camada de Entrada (FastAPI):** Recepção e validação estrita de schemas de planilhas (`.xlsx` e `.csv`) diretamente na memória RAM via buffers (`io.BytesIO`), eliminando gargalos de escrita em disco.
2. **Motor Core Matemático (Pandas & NumPy):** Algoritmo otimizado de dupla validação. Busca imediata em tabelas Hash com complexidade $O(1)$ pareada com filtros vetorizados por janela de data no NumPy, com mecanismo de fallback estruturado (_Subset-Sum Limitado_) para identificar agrupamentos complexos de lançamentos.
3. **Escalabilidade (Celery & Redis):** Desacoplamento completo do processamento pesado da requisição HTTP. O usuário recebe um protocolo de rastreamento (`task_id`) instantaneamente, enquanto as filas são gerenciadas em background por trabalhadores especialistas.
4. **Persistência & BI (PostgreSQL & SQLAlchemy):** Armazenamento estruturado de metadados de execução (linhas lidas, taxas de assertividade, volumetria) para servir de fundação analítica para painéis de Business Intelligence.
5. **Cérebro de IA (Google Gemini):** Módulo de auditoria cognitiva que higieniza e anonimiza dados sensíveis (LGPD/Mapeamento via Regex de CPFs e CNPJs) antes de submeter pendências à IA, gerando pareceres técnicos automatizados sobre distorções contábeis.

---

## 🛠️ Tecnologias Utilizadas

- **Back-end:** [FastAPI](https://fastapi.tiangolo.com/) (Python 3.13)
- **Manipulação de Dados:** [Pandas](https://pandas.pydata.org/) & [NumPy](https://numpy.org/)
- **Fila de Mensageria:** [Celery](https://docs.celeryq.dev/) & [Redis](https://redis.io/)
- **Banco de Dados:** [PostgreSQL](https://www.postgresql.org/) & [SQLAlchemy](https://www.sqlalchemy.org/)
- **Inteligência Artificial:** [Google Generative AI](https://ai.google.dev/) (Gemini Pro)
- **Documentação & Validação:** [Pydantic v2](https://docs.pydantic.dev/)
- **Ambiente Virtual & Dependências:** [Poetry](https://python-poetry.org/)
- **Orquestração de Infraestrutura:** [Docker](https://www.docker.com/) & Docker Compose
- **Testes Automatizados:** [Pytest](https://docs.pytest.org/) & HTTPX

---

## 📂 Estrutura Estrutural do Projeto

```text
projeto/
├── app/
│   ├── api/             # Roteadores HTTP especialistas
│   │   ├── conciliation.py # Upload, status e download
│   │   └── stats.py        # Endpoints analíticos para o BI
│   ├── core/            # Configurações globais e regras de negócio invariáveis
│   │   ├── database.py     # Conexão e sessão com o PostgreSQL
│   │   ├── engine.py       # Motor matemático de conciliação (Híbrido)
│   │   ├── models.py       # Entidades mapeadas no banco (ORM)
│   │   └── schemas.py      # Contratos de entrada e saída (Pydantic)
│   ├── services/        # Serviços auxiliares de IO e inteligência
│   │   ├── exporter.py     # Geração e bufferização de arquivos Excel multi-aba
│   │   ├── file_parser.py  # Conversão em memória e validações de cabeçalhos
│   │   └── llm_agent.py    # Sanitização LGPD (Regex) e chamadas ao Gemini
│   ├── workers/         # Orquestração do processamento assíncrono
│   │   ├── celery_app.py   # Inicialização e configuração do Broker/Backend
│   │   └── tasks.py        # Definição das tarefas em background
│   └── main.py          # Ponto de entrada do aplicativo FastAPI e setup de tabelas
├── tests/               # Suíte de testes automatizados de integração
│   ├── __init__.py
│   └── test_api.py
├── docker-compose.yml   # Definição dos containers do Redis e PostgreSQL
├── pyproject.toml       # Dependências gerenciadas pelo Poetry
└── README.md            # Documentação do projeto
⚡ Como Rodar o Projeto Localmente
Pré-requisitos
Python 3.13 instalado

Poetry configurado

Docker e Docker Compose ativos

1. Clonar o Repositório e Instalar Dependências
Bash


git clone https://github.com/seu-usuario/api-conciliacao-bancaria.git
cd api-conciliacao-bancaria
poetry install
2. Subir a Infraestrutura de Banco e Mensageria
Na raiz do projeto, inicialize os serviços de infraestrutura isolados:

Bash


docker-compose up -d
Isso criará de forma persistente o Redis (porta 6379) e o PostgreSQL (porta 5432).

3. Iniciar o Servidor Back-end (FastAPI)
Ative o ambiente virtual e suba a API HTTP com live-reload ativo:

Bash


poetry run uvicorn main:app --reload
A API estará acessível em http://127.0.0.1:8000. O ecossistema de documentação dinâmica e interativa (Swagger) estará disponível em http://127.0.0.1:8000/docs.

4. Inicializar o Worker do Celery
Abra um novo terminal na raiz do projeto e ative o operário em segundo plano:

Bash


poetry run celery -A app.workers.celery_app worker --loglevel=info
🧪 Rodando os Testes Automatizados
A integridade das rotas fundamentais, interceptação de payloads corrompidos e restrições de extensões de arquivos pode ser verificada executando:

Bash


poetry run pytest tests/
🛣️ Estrutura de Endpoints da API
📊 Grupo: Conciliação
POST /api/v1/conciliation/upload

Função: Recebe o arquivo de Extrato (extrato) e Razão (razao), valida a estrutura das colunas e despacha para a fila assíncrona. Recebe opcionalmente uma api_key do Gemini.

Retorno: JSON contendo o task_id e status processing.

GET /api/v1/conciliation/status/{task_id}

Função: Consulta o estado atual da fila no Redis. Se concluída com sucesso, expõe a URL de download.

GET /api/v1/conciliation/download/{task_id}

Função: Transmite via streaming um arquivo binário Excel gerado em memória, estruturado com as abas: Conciliados, Razao_Pendentes, Extrato_Pendentes e Analise_IA (se ativado).

📈 Grupo: Estatísticas BI
GET /api/v1/stats/summary

Função: Agrega registros de todas as execuções contidas no banco de dados para alimentar dashboards. Devolve volumetria total e taxas percentuais de eficiência algorítmica.

⚙️ Grupo: Sistema
GET /health

Função: Healthcheck de verificação de atividade do servidor central.

🔒 Segurança e Privacidade de Dados (LGPD)
O projeto conta com um mecanismo ativo de higienização de string. Antes de qualquer tráfego de dados com o provedor de IA (Google Gemini), os campos textuais passam por um filtro baseado em expressões regulares complexas (Regex) que detectam e substituem CPFs e CNPJs pela tag padrão [CPF REMOVIDO] ou [CNPJ REMOVIDO], assegurando o sigilo bancário das operações.
```
