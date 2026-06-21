from app.api.routes import auth, users, utils

from fastapi import APIRouter

api_router = APIRouter(prefix="/v1")


api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(utils.router)
