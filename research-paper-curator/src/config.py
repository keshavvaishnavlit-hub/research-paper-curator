from functools import lru_cache
from pydantic_settings import BaseSettings,SettingConfigDict

class Settings(BaseSettings):
    model_config = SettingConfigDict(env_file=".env",env_file_encoding="utf-8", extra="ignore")

    app_name :str = "research-paper-curator"
    database_url :str 
    opensearch_host :str

def get_settings() -> Settings:
    return Settings()