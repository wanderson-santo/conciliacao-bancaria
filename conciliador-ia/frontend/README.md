Aqui está o template estruturado para o **README do Front-end**. Ele foi pensado para manter o mesmo nível técnico e profissional do seu back-end, detalhando as tecnologias modernas que escolhemos e como a arquitetura das pastas foi organizada.

Crie o arquivo **`README.md`** dentro da pasta **`frontend`** e cole o conteúdo abaixo:

---

```markdown
# 🖥️ Front-end: Interface de Conciliação Bancária

Aplicação Single Page (SPA) moderna, reativa e tipada construída para gerenciar a interação do usuário com o motor de Inteligência Artificial e cruzamento de dados contábeis. Focada em performance, acessibilidade e feedback visual em tempo real.

---

## 📌 Resumo do Trabalho Desenvolvido

A interface foi desenhada seguindo os princípios modernos de desenvolvimento web, separando responsabilidades e garantindo uma experiência fluida:
1. **Gerenciamento de Estado Assíncrono:** Utilização do TanStack Query para orquestrar mutações (envio de arquivos) e consultas (polling do status da tarefa a cada 3 segundos), eliminando a complexidade de `useStates` e `useEffects` manuais.
2. **Formulários e Validação:** Implementação de `React Hook Form` pareado com `Zod` para garantir que o usuário não consiga enviar requisições sem os arquivos corretos.
3. **Design System:** Adoção do `shadcn/ui` e `Tailwind CSS v4` para componentes acessíveis, consistentes e com suporte nativo a temas visuais.
4. **Comunicação Desacoplada:** Centralização das chamadas HTTP via `Axios` na camada de serviços (`services/api.ts`), abstraindo as rotas do back-end para os Hooks do React.

---

## 🛠️ Tecnologias Utilizadas

- **Core:** [React 18+](https://react.dev/) & [Vite](https://vitejs.dev/)
- **Linguagem:** [TypeScript](https://www.typescriptlang.org/)
- **Estilização:** [Tailwind CSS v4](https://tailwindcss.com/)
- **Biblioteca de Componentes UI:** [shadcn/ui](https://ui.shadcn.com/) (Baseado em Radix UI)
- **Data Fetching & Cache:** [TanStack Query v5](https://tanstack.com/query/latest) (React Query)
- **Roteamento:** [React Router DOM v6](https://reactrouter.com/)
- **Validação de Schemas:** [Zod](https://zod.dev/)
- **Cliente HTTP:** [Axios](https://axios-http.com/)
- **Ícones:** [Lucide React](https://lucide.dev/)

---

## 📂 Arquitetura de Pastas (`/src`)

A estrutura do projeto segue o padrão de componentes por domínio e responsabilidade técnica:

```text
frontend/
├── public/              # Assets estáticos (ícones, imagens)
├── src/
│   ├── components/      # Componentes visuais e blocos de construção
│   │   ├── ui/          # Componentes base do shadcn/ui (Botões, Cards, etc.)
│   │   ├── AIKeyInput.tsx
│   │   ├── Sidebar.tsx
│   │   ├── TaskTracker.tsx
│   │   └── UploadDropzone.tsx
│   ├── hooks/           # Lógica de negócio encapsulada (React Query)
│   │   ├── useConciliation.ts
│   │   └── useDashboard.ts
│   ├── layouts/         # Estruturas base de página (ex: com barra lateral)
│   │   └── AppLayout.tsx
│   ├── pages/           # Views conectadas às rotas
│   │   ├── Dashboard.tsx
│   │   └── Home.tsx
│   ├── services/        # Integração HTTP com a API (FastAPI)
│   │   └── api.ts
│   ├── App.tsx          # Configuração de Provedores e Rotas principais
│   └── main.tsx         # Ponto de montagem do React no DOM
├── components.json      # Configuração de mapeamento do shadcn/ui
├── tailwind.config.js   # Regras de tema e cores
├── tsconfig.app.json    # Regras rigorosas do TypeScript para o código
└── vite.config.ts       # Configurações do bundler e aliases de caminho (@/)

```

---

## ⚡ Como Rodar o Projeto Localmente

### Pré-requisitos

* [Node.js](https://nodejs.org/) (versão 18 ou superior)
* Gerenciador de pacotes (`npm`, `yarn` ou `pnpm`)
* **O Back-end (FastAPI) deve estar rodando** na porta `8000` para que as funcionalidades de rede operem corretamente.

### 1. Instalar Dependências

Navegue até a pasta `frontend` do monorepo e instale os pacotes necessários:

```bash
cd frontend
npm install

```

### 2. Executar o Servidor de Desenvolvimento

Inicie o Vite. Ele criará um servidor local com Hot Module Replacement (HMR):

```bash
npm run dev

```

A aplicação ficará disponível imediatamente em `http://localhost:5173`.

### 3. Gerar Build de Produção

Para compilar o projeto para implantação (arquivos minificados e otimizados):

```bash
npm run build

```

Os arquivos prontos para o deploy serão gerados na pasta `/dist`.

---

## 🔗 Comunicação com a API

Por padrão, a camada de serviços (`src/services/api.ts`) está configurada para se comunicar com o `localhost` na porta `8000`.
Caso o servidor backend mude de endereço em um ambiente de produção, modifique a `baseURL` instanciada no Axios ou aponte-a para uma variável de ambiente (ex: `import.meta.env.VITE_API_URL`).

```

```