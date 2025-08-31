from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from pathlib import Path

class Settings(BaseSettings):
    arxiv_categories: list[str] = Field(default_factory=lambda : ["cs.AI","cs.IR","cs.HC","cs.SE"])
    arxiv_query_extra: str = "(ti:LLM OR ti:Transformer OR ti:RAG)"
    arxiv_max_results: int = 3
    timezone: str = "Asia/Kolkata"
    schedule_hour: int = 10
    schedule_minute: int = 0
    download_dir: Path = Path("data/raw")
    http_timeout_seconds: int = 10
    user_agent: str="research-assistant-api/1.0 (vkriat@gmail.com)"
    arxiv_api: str = "https://api.arxiv.org/api/query"

    model_config = SettingsConfigDict(env_file=".env", env_prefix="", case_sensitive=False)

settings = Settings()
settings.download_dir.mkdir(parents=True, exist_ok=True)


