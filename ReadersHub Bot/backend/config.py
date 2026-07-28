from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "ReadersHub AI"
    environment: str = "development"

    readershub_rss_url: str = ""

    llm_provider: str = "ollama"
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "qwen2.5:7b"

    gemini_api_key: str = ""
    gemini_model: str = "gemini-1.5-flash"

    embedding_provider: str = "ollama"
    embedding_model: str = "nomic-embed-text:latest"
    chroma_path: str = "../chroma"
    database_url: str = "sqlite:///./readershub.db"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
