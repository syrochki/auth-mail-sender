import uuid

from pydantic import BaseModel, EmailStr, ConfigDict


class EmailSendS(BaseModel):
    id: uuid.UUID
    email: EmailStr
    first_name: str
    last_name: str

    model_config = ConfigDict(from_attributes=True)
