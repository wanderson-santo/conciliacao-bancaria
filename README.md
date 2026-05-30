# 🤖 Conciliador Bancário Inteligente (IA)

Uma plataforma Full-Stack desenvolvida para automatizar e otimizar o processo de conciliação entre extratos bancários e razões contábeis. O sistema utiliza a API do Google Gemini para realizar análises inteligentes de linhas não correspondentes, aumentando a assertividade da conciliação.

## 🏗️ Arquitetura do Projeto (Monorepo)

Este repositório adota a estrutura de **Monorepo**, contendo tanto o código da interface de usuário (Front-end) quanto o servidor e regras de negócio (Back-end) no mesmo lugar.

### 💻 Front-end (`/frontend`)
Interface moderna, rápida e responsiva construída com foco na experiência do usuário e na observabilidade do processamento de arquivos.
* **Framework:** React com Vite
* **Linguagem:** TypeScript
* **Estilização e UI:** Tailwind CSS v4 + shadcn/ui
* **Gerenciamento de Estado/Cache:** TanStack Query (React Query)
* **Formulários:** React Hook Form + Zod

### ⚙️ Back-end (`/backend`)
API robusta de alta performance, preparada para processamento assíncrono e integração com Inteligência Artificial.
* **Framework:** FastAPI
* **Linguagem:** Python 3.x
* **Gerenciador de Pacotes:** Poetry
* **Inteligência Artificial:** Integração com Google Gemini
* **Processamento Assíncrono:** (Celery/Workers - se aplicável)

---

## 🚀 Principais Funcionalidades

- **Upload Simplificado:** Interface *drag-and-drop* para envio simultâneo de arquivos `.xlsx` ou `.csv` (Extrato e Razão).
- **Rastreamento em Tempo Real:** Sistema de *polling* automático que informa o status exato do processamento na tela do usuário.
- **Análise Inteligente:** Algoritmo que cruza os dados exatos e delega as divergências para a IA analisar padrões e sugerir conciliações.
- **Dashboard de BI:** Painel gerencial atualizado em tempo real com métricas de volumetria, taxas de sucesso e pendências.
- **Exportação:** Geração automática da planilha resultante com o status de cada transação.

---

## 🛠️ Como Executar o Projeto

Como o projeto está dividido em duas partes principais, você precisará iniciar o Front-end e o Back-end separadamente (ou utilizar o Docker). 

Para instruções detalhadas de configuração de ambiente, variáveis e execução de cada serviço, consulte a documentação específica nas pastas:

👉 **[Documentação do Back-end (API em Python)](./backend/README.md)** 👉 **[Documentação do Front-end (Interface em React)](./frontend/README.md)**

### Executando com Docker (Recomendado)
Se você tiver o Docker instalado, pode subir toda a infraestrutura com um único comando a partir da raiz do projeto:

```bash
docker-compose up --build