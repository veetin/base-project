# base-project

Base/template para construir uma API REST com **FastAPI**, **SQLAlchemy assíncrono** e **MySQL** (driver `aiomysql`). O projeto já traz a estrutura de pastas, a configuração por variáveis de ambiente e as tarefas de desenvolvimento prontas para começar.

## Requisitos

- **Python 3.13** — versão fixada em [`.python-version`](.python-version)
- **[uv](https://docs.astral.sh/uv/)** — gerenciador de pacotes do projeto

## Instalação

```bash
uv sync --all-groups
```

Isso cria o `.venv`, resolve a versão do Python declarada e instala as dependências do `pyproject.toml` (incluindo o grupo de desenvolvimento: pytest, ruff, taskipy, pre-commit).

## Variáveis de ambiente

A configuração é lida de um arquivo `.env` na raiz (ver [`config/__init__.py`](config/__init__.py)):

| Variável | Obrigatória | Descrição |
| --- | --- | --- |
| `DATABASE_URL` | Sim | URL de conexão assíncrona do SQLAlchemy |

Exemplo de formato para MySQL via aiomysql:

```env
DATABASE_URL=mysql+aiomysql://usuario:senha@localhost:3306/nome_do_banco
```

## Comandos (taskipy)

Declarados em `pyproject.toml` — executar com `uv run task <nome>`:

| Comando | O que faz |
| --- | --- |
| `task start` | Sobe a API com `uvicorn app.main:app --reload` na porta **8026** |
| `task test` | Roda a suíte com `pytest --cov -vv` |
| `task lint` | `ruff check . --fix` |
| `task format` | `ruff check . --fix && ruff format .` |
| `task up` | `docker compose up -d` *(planejado — o `docker-compose.yml` ainda não existe no repositório)* |
| `task down` | `docker compose down` *(idem)* |

## Estrutura de pastas

```
app/
  main.py                  # entrypoint (uvicorn app.main:app)
  api/
    routers/               # rotas da API
    schemas/               # schemas pydantic
    services/              # regras de negócio
    dependecies/           # dependências FastAPI (sic — nome real da pasta)
  infrastructure/
    db/
      dependencies.py      # engine + sessão assíncrona (get_db_session)
      models/              # modelos SQLAlchemy
      repositories/        # camada de acesso a dados
  utils/
config/                    # configuração via .env (pydantic-settings)
tests/                     # suíte pytest
```

## Testes

```bash
uv run task test      # ou diretamente: uv run pytest
```

A suíte está configurada em `pyproject.toml` (`testpaths = ["tests"]`, `asyncio_mode = "auto"`).
