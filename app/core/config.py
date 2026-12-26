from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Pain Communication System"
    app_version: str = "1.2.0"
    app_description: str = (
        "A cautious, educational tool for organizing self-reported pain information."
    )
    disclaimer: str = (
        "This is educational information, not a diagnosis or a substitute for "
        "professional medical care."
    )
    openrouter_api_key: str | None = None
    openrouter_model: str = "openai/gpt-4o-mini"
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    request_timeout_seconds: float = 30.0


settings = Settings()
