# API FastAPI + SQLAlchemy

CRUD de Usuário com Perfil usando ORM (SQLAlchemy) para a atividade.

## Requisitos

- Python 3.11+
- MySQL 8+

## Dependências

Instale com:

```bash
pip install -r requirements.txt
```

Principais dependências:
- FastAPI 0.116.1
- SQLAlchemy 2.0.43 (ORM)
- PyMySQL 1.1.1

## Configuração de banco

A conexão padrão está em `database.py`:

- host: localhost
- user: root
- password: 123456
- database: db_api_2026

Se precisar, ajuste a `DATABASE_URL` via variável de ambiente.

### Rodar sem MySQL (somente para testes)

Você pode usar SQLite local e testar normalmente no Postman:

```bash
$env:DATABASE_URL="sqlite:///./atividade.db"
uvicorn main:app --reload
```

Com isso, o SQLAlchemy cria o banco `atividade.db` automaticamente.

## Executar

```bash
uvicorn main:app --reload
```

## Endpoints

- `POST /api/usuarios` cria usuário com perfil no mesmo payload
- `GET /api/usuarios` lista usuários com dados do perfil
- `GET /api/usuarios/{id}` busca um usuário com perfil
- `PUT /api/usuarios/{id}` atualiza usuário (e perfil opcionalmente)
- `DELETE /api/usuarios/{id}` remove usuário e seu perfil

## Exemplo de payload (POST)

```json
{
  "nome": "Ana",
  "email": "ana@email.com",
  "senha": "123456",
  "profile": {
    "perfil_nome": "Administrador"
  }
}
```
