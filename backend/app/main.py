import logging
import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.database import Base, SessionLocal, engine
from app.routers import people
from app.services.external_api import ExternalApiClient
from app.services.person_service import PersonService

logger = logging.getLogger(__name__)

def _resolve_static_dir() -> Path:
    base = Path(__file__).resolve().parent.parent
    candidates = [
        base / "frontend" / "dist",
        base.parent / "frontend" / "dist",
    ]
    for path in candidates:
        if path.exists():
            return path
    return candidates[-1]


STATIC_DIR = _resolve_static_dir()


def _load_initial_data() -> None:
    if os.environ.get("TESTING") == "1":
        return
    
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        service = PersonService(db)
        current = service.count()
        if current < settings.startup_load_count:
            to_load = settings.startup_load_count - current
            loaded = service.load_from_api(to_load)
    except Exception:
        logger.exception("Ошибка начальной загрузки данных")
    finally:
        db.close()

app = FastAPI(title="Random People App")
app.include_router(people.router)


@app.on_event("startup")
def startup_event():
    _load_initial_data()


@app.get("/api/health")
def health():
    return {"status": "ok"}


def _serve_spa_index():
    index_path = STATIC_DIR / "index.html"
    if index_path.exists():
        return FileResponse(index_path)
    return {"message": "Frontend не собран. Запустите npm run build в папке frontend."}


if STATIC_DIR.exists():
    assets_dir = STATIC_DIR / "assets"
    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")

    @app.get("/")
    async def spa_root():
        return _serve_spa_index()

    @app.get("/user/{person_id}")
    async def spa_user(person_id: int):
        return _serve_spa_index()

    @app.get("/random")
    async def spa_random():
        return _serve_spa_index()
