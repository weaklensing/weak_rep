from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    app_name: str = "OpenCode LLM Router"
    debug: bool = True
    
    openai_api_key: Optional[str] = None
    openai_api_base: Optional[str] = None
    openai_model: str = "gpt-3.5-turbo"
    
    chroma_persist_dir: str = "./data/chroma"
    
    mcp_servers: list[str] = []
    
    class Config:
        env_file = ".env"


settings = Settings()
