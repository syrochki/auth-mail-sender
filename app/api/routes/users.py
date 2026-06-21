from fastapi import APIRouter, Depends

from app.users.deps import current_active_user

from typing import Any


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me")
async def read_user_me(user=Depends(current_active_user)) -> Any:  # type: ignore
    return user
