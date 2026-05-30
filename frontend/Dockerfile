# Estágio 1: Build da aplicação
FROM node:22-alpine AS builder

WORKDIR /app

# Copia os arquivos de dependência e instala
COPY package*.json ./
RUN npm install

# Copia o resto do código e gera o build de produção
COPY . .
RUN npm run build

# Estágio 2: Servidor Web
FROM nginx:alpine

# Copia o código compilado do estágio anterior para a pasta pública do Nginx
COPY --from=builder /app/dist /usr/share/nginx/html

# Expõe a porta padrão do Nginx
EXPOSE 80

# Comando para manter o Nginx rodando em segundo plano
CMD ["nginx", "-g", "daemon off;"]