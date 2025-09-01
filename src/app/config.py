from pydantic import BaseModel
from typing import List
import os, pathlib

class Settings(BaseModel):
    app_env: str = os.getenv("APP_ENV", "dev")
    app_name: str = os.getenv("APP_NAME", "ai-kb-open")
    data_dir: str = os.getenv("DATA_DIR", str(pathlib.Path(__file__).resolve().parents[2] / "data"))
    api_keys: List[str] = [k.strip() for k in os.getenv("API_KEYS", "devkey123").split(",")]
    default_purposes: List[str] = [p.strip() for p in os.getenv("DEFAULT_PURPOSES", "kb-query,kb-import,consent,dsr,audit").split(",")]
    purpose_catalog: List[str] = [
        "kb-query", "kb-import", "consent", "audit", "dsr"
    ]

settings = Settings()
