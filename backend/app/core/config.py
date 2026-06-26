from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Cashback Rewards Platform"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"

    gemini_api_key: str 
    OPENAI_API_KEY: str 

    model_config = SettingsConfigDict(
        env_file=(".env", ",env"),
        extra="ignore"
    )


settings = Settings()