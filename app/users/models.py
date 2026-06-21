from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import ForeignKey, text, Integer

from fastapi_users.db import SQLAlchemyBaseUserTableUUID

from app.infra.db.database import Base, str_uniq


class User(SQLAlchemyBaseUserTableUUID, Base):
    __tablename__ = "users"

    first_name: Mapped[str]
    last_name: Mapped[str]
    role_id: Mapped[int] = mapped_column(
        ForeignKey("roles.id"), server_default=text("1")
    )
    role: Mapped["Role"] = relationship(back_populates="users", lazy="joined")


class Role(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str_uniq]
    users: Mapped[list["User"]] = relationship(back_populates="role")
