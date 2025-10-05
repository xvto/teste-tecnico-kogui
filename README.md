# Desafio Projeto — Instruções para rodar

Este repositório contém uma pequena aplicação Django com um serviço PostgreSQL e um serviço n8n (workflow). As instruções abaixo cobrem como executar localmente com Docker Compose e como executar em modo desenvolvimento sem Docker.

> Requisitos: Docker & Docker Compose (ou Docker Compose V2 via `docker compose`) para a forma recomendada.

## Executando com Docker Compose (recomendado)

1. Copie o arquivo de variáveis de ambiente e preencha os valores:

```bash
cp .env.example .env
# edite .env e defina SECRET_KEY, N8N_WEBHOOK_URL (opcional) e as credenciais do Postgres se quiser sobrescrever
```

2. Construa e inicie os serviços:

```bash
# Build e start (Docker Compose v2)
docker compose up --build

# ou (Docker Compose v1)
docker-compose up --build
```

3. O Django ficará disponível em http://localhost:8000. A DB PostgreSQL escuta na porta 5432 na sua máquina (mapeada) e o n8n em 5678.

Observações:
- O serviço `challenge_web` executa automaticamente `makemigrations`, `migrate` e `collectstatic` no startup (veja `docker-compose.yml`).
- Em produção, ajuste `DEBUG=False` e configure um servidor reverso (nginx) e SSL.


## Executando sem Docker (modo desenvolvimento)

1. Crie e ative um virtualenv, instale dependências:

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r challenge_web/requirements.txt
```

2. Configure as variáveis de ambiente (veja `.env.example`) ou exporte no shell.

3. Rode migrações e o servidor:

```bash
cd challenge_web
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```


## Variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto (veja `.env.example`). As variáveis mais importantes:

- SECRET_KEY: chave secreta Django (troque em produção)
- POSTGRES_DB: nome do banco (padrão `challenge`)
- POSTGRES_USER: usuário do banco (padrão `challenge_user`)
- POSTGRES_PASSWORD: senha do banco (padrão `challenge_pass`)
- POSTGRES_HOST: host do banco (`challenge_db` no docker-compose)
- POSTGRES_PORT: porta do banco (5432)
- N8N_WEBHOOK_URL: (opcional) URL do n8n a ser usada pela aplicação

Coloque essas variáveis no `.env` na raiz do projeto para que o serviço `challenge_web` e os scripts leiam corretamente.
