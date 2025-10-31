from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    APP_NAME: str = "Address Book"

    # Database
    DATABASE_URL: str = "sqlite:///./address_book.db"

    # JWT configuration
    SECRET_KEY: str = Field("supersecretkey123", env="SECRET_KEY")
    ALGORITHM: str = Field("HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(60, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    LOG_DIR: str = Field(default="./logs")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
