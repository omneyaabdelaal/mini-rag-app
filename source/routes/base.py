from fastapi import APIRouter ,Depends  
# import os
from helpers.config import get_settings, Settings


base_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],
)

@base_router.get("/")
async def read_root(settings: Settings = Depends(get_settings)):
    # app_name = os.getenv("APP_NAME")
    # app_version = os.getenv("APP_VERSION")
    
    app_name = settings.APP_NAME
    app_version = settings.APP_VERSION
    
    return {
        "message": "Welcome to the RAG App!",
        "app_name": app_name,
        "app_version": app_version
        }
