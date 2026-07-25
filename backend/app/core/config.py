from pydantic import BaseModel


class Settings(BaseModel):
    PROJECT_NAME: str = "RetailSense AI"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "AI-Powered Retail Intelligence Platform"


settings = Settings()