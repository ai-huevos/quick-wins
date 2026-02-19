from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "Gestion de Horarios API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # WhatsApp / Kapso
    KAPSO_API_TOKEN: Optional[str] = None
    KAPSO_API_URL: str = "https://api.kapso.io/v1"
    
    # Environment
    ENVIRONMENT: str = "development"
    
    class Config:
        env_file = ".env"

settings = Settings()
