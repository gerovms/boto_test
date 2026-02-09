from fastapi import FastAPI

from api.routers import api_router
from db.db import init_db
from utils.logging import setup_logging


def create_app() -> FastAPI:
    setup_logging()
    app = FastAPI(title="URL shortener")

    init_db()
    app.include_router(api_router)

    return app


app = create_app()
