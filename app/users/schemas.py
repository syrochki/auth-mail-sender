import uuid

from fastapi_users import schemas

from pydantic import BaseModel, Field, computed_field, ConfigDict


class RoleModel(BaseModel):
    id: int
    name: str
    model_config = ConfigDict(from_attributes=True)


class UserRead(schemas.BaseUser[uuid.UUID]):
    first_name: str
    last_name: str
    role: RoleModel = Field(exclude=True)

    @computed_field
    def role_name(self) -> str:
        return self.role.name

    @computed_field
    def role_id(self) -> int:
        return self.role.id


class UserCreate(schemas.BaseUserCreate):
    first_name: str
    last_name: str
    role_id: int


class UserUpdate(schemas.BaseUserUpdate):
    first_name: str
    last_name: str
    role_id: int
