FROM node:24-alpine AS build

WORKDIR /app
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci --no-fund
COPY frontend/ ./
COPY docs/fixtures/sample-cv-synthetic.json /docs/fixtures/sample-cv-synthetic.json
RUN npm run build

FROM nginx:1.27-alpine

ENV PORT=8080
COPY frontend/nginx.conf.template /etc/nginx/templates/default.conf.template
COPY --from=build /app/dist /usr/share/nginx/html

EXPOSE 8080
