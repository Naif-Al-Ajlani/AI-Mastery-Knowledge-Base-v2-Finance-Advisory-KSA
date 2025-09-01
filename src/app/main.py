from fastapi import FastAPI, Depends
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from .config import settings
from .security import verify_api_key
from .routers import kb, privacy

DOCS_DIR = Path(__file__).resolve().parents[2] / "docs"

def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name)
    app.include_router(kb.router)
    app.include_router(privacy.router)

    if DOCS_DIR.exists():
        app.mount("/assets", StaticFiles(directory=str(DOCS_DIR)), name="assets")

    @app.get("/health")
    def health():
        return {"status": "ok", "env": settings.app_env}

    @app.get("/ping")
    def ping(_api_key: str = Depends(verify_api_key)):
        return {"pong": True}

    @app.get("/pricing", response_class=HTMLResponse)
    def pricing():
        html_path = DOCS_DIR / "pricing.html"
        if not html_path.exists():
            return HTMLResponse("<h1>Pricing page not found</h1>", status_code=404)
        return HTMLResponse(html_path.read_text(encoding="utf-8"))

    return app
