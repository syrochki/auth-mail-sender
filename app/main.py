from fastapi import FastAPI, APIRouter

from starlette.middleware.cors import CORSMiddleware

from app.api.main import api_router
from app.core.config import settings, database_url
from app.events.brokers import main

from contextlib import asynccontextmanager

from typing import AsyncGenerator


router = APIRouter()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:

    # FastStream broker
    await main.broker.start()

    try:
        yield
    finally:

        # FastStream broker
        await main.broker.stop()


def create_app() -> FastAPI:
    app = FastAPI(
        lifespan=lifespan,
        title=settings.APP_NAME,
        description="Mail authentication and registration tests backend app",
    )

    origins = (settings.FRONTEND_HOST, settings.NATS_URL, database_url)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/")
    def main_page() -> dict[str, str]:
        return {"message": "Hello"}

    app.include_router(api_router, prefix="/api")

    return app


app = create_app()
