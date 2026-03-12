from fastapi import APIRouter
from app.api.routes import router as basic_router

api_router = APIRouter()
api_router.include_router(basic_router, tags=["basic"])
