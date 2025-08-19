from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    kumo_api_key: str
    openai_api_key: str

    model_config = SettingsConfigDict(
        env_file="credentials.env",
        env_file_encoding="utf-8",
    )

config = Settings()
