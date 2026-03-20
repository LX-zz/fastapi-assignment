from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "FastAPI Assignment"
    debug: bool = True
    api_version: str = "1.0.0"
    secret_key: str = "your-super-secret-key-change-this-in-production-123456"
    session_max_age: int = 300
    session_renew_threshold: int = 180
    
    model_config = {
        "extra": "ignore"  # Разрешаем игнорировать дополнительные поля из .env
    }

settings = Settings()
