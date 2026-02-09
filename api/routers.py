from fastapi import APIRouter

from api.endpoints.url import router as url_router

api_router = APIRouter()
api_router.include_router(url_router)
