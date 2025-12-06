from loguru import logger
from pydantic import BaseModel, Field  # noqa
from pydantic_settings import BaseSettings


class LoadEnvFile(BaseSettings):
    model_config = {
        "env_file": ".env",
        "extra": "allow",
        "env_file_encoding": "utf-8",
    }


class Database(BaseSettings):
    """Configurações do banco de dados."""

    url: str = Field(alias="DATABASE_URL")

    model_config = {
        "extra": "allow",
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "populate_by_name": True,
    }


class Config(BaseModel):
    """Configuração principal da aplicação."""
    database: "Database"

    model_config = {
        "extra": "allow",
    }


config = Config.model_construct(

    database=Database(),  # type: ignore[call-arg]
)


logger.add(
    "logs/app.log",
    rotation="2 MB",
    compression="zip",
    retention="1 week",
    format="{time:YYYY-MM-DD at HH:mm:ss} | {level} | {message} | {file} | {function} | {line}",
)


if __name__ == "__main__":
    logger.info("Config loaded")
    logger.info(f"Config: {config}")