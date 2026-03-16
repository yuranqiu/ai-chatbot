from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """应用配置管理类：从环境变量和 .env 文件加载配置"""

    app_name: str = "LiteChat"
    openai_api_key: str = ""
    default_model: str = ""
    base_url: str = ""

    # 优先加载 .env 文件中的配置
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=False, extra="ignore"
    )


# 全局配置实例
settings = Settings()
