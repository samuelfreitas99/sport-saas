# API do Projeto

## Requisitos

- Docker (opcional)

## Instalação

1. Clone o repositório.
2. Crie um arquivo `.env` com as variáveis de ambiente necessárias:
    ```
    DATABASE_URL=postgresql://postgres:postgres@localhost:5432/sport_saas
    JWT_SECRET=your-secret-key
    JWT_ALG=HS256
    ACCESS_TOKEN_MINUTES=30
    ```
3. Inicie o ambiente com Docker Compose:
    ```sh
    docker-compose up -d
    ```

## Modo Local (venv + uvicorn)

1. Clone o repositório.
2. Crie um arquivo `.env` com as variáveis de ambiente necessárias:
    ```
    DATABASE_URL=postgresql://postgres:postgres@localhost:5432/sport_saas
    JWT_SECRET=your-secret-key
    JWT_ALG=HS256
    ACCESS_TOKEN_MINUTES=30
    ```
3. Crie um ambiente virtual e instale as dependências:
    ```sh
    python -m venv .venv
    source .venv/bin/activate  # No Windows use `.\venv\Scripts\activate`
    poetry install
    ```
4. Inicie a aplicação:
    ```sh
    uvicorn app.main:app --reload
    ```

## Testes

