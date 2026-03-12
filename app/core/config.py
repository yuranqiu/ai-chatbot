from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Chatbot"
    OpenAI_API_Key: str = ""
    default_model: str = ""

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
