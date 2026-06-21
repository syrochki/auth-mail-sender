from fastapi import APIRouter


router = APIRouter(tags=["utils"])


@router.get("/healthcheck/")
async def app_healthcheck() -> bool:
    return True
