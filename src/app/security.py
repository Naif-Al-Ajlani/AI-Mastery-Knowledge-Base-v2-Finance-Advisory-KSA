from fastapi import Header, HTTPException, status
from typing import Optional, List
from .config import settings

def verify_api_key(x_api_key: Optional[str] = Header(None)) -> str:
    if x_api_key and x_api_key in settings.api_keys:
        return x_api_key
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or missing API key")

def require_purposes(purposes: List[str]):
    for p in purposes:
        if p not in settings.purpose_catalog:
            raise HTTPException(status_code=400, detail=f"Unknown purpose '{p}'")
