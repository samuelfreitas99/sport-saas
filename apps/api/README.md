# API do Projeto

## Requisitos

- Python 3.8+
- PostgreSQL
- Redis
- Docker (opcional)

## Instalação

1. Clone o repositório.
2. Crie um arquivo `.env` com as variáveis de ambiente necessárias:
    ```
    DATABASE_URL=postgresql://user:password@localhost/dbname
    JWT_SECRET=your-secret-key
    JWT_ALG=HS256
    ACCESS_TOKEN_MINUTES=30
    ```
3. Instale as dependências:
    ```sh
    poetry install
    ```
4. Crie o banco de dados e as tabelas:
    ```sh
    alembic upgrade head
    ```
5. Inicie a aplicação:
    ```sh
    poetry run uvicorn app.main:app --reload
    ```

## Testes

