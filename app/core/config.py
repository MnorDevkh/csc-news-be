from pydantic import PostgresDsn, field_validator
from pydantic_settings import BaseSettings
from typing import Optional, Any
from pydantic_core.core_schema import ValidationInfo


class Settings(BaseSettings):
    # API settings
    API_V1_STR: str = "/api/v1"

    # JWT Settings
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Database settings
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = 123
    POSTGRES_DB: str = "csc_news_db"
    DATABASE_URL: Optional[PostgresDsn] = None

    print(POSTGRES_SERVER, POSTGRES_USER, POSTGRES_PASSWORD, DATABASE_URL)

    @field_validator("DATABASE_URL", mode="before")
    def assemble_db_connection(cls, v: Optional[str], info: ValidationInfo) -> Any:
        if isinstance(v, str):
            return v
        return f"postgresql://{info.data.get('POSTGRES_USER')}:{info.data.get('POSTGRES_PASSWORD')}@{info.data.get('POSTGRES_SERVER')}/{info.data.get('POSTGRES_DB')}"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()