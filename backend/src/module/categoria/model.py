from datetime import datetime
from enum import Enum
from typing import TYPE_CHECKING
from uuid import UUID

from sqlmodel import DateTime, Field, Relationship, SQLModel

from src.lib.now_utc import now_utc

if TYPE_CHECKING:
    from src.module.movimiento.model import Movement


class CategoryType(str, Enum):
    income = "income"
    expense = "expense"


class CategoryBase(SQLModel):
    category_type: CategoryType
    name: str


class Category(CategoryBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)

    movements: list[Movement] = Relationship(back_populates="category")

    created_at: datetime = Field(
        default_factory=now_utc,
        sa_type=DateTime(timezone=True),
    )
    updated_at: datetime = Field(
        default_factory=now_utc,
        sa_type=DateTime(timezone=True),
        sa_column_kwargs={"onupdate": now_utc},
    )


class CategoryPublic(CategoryBase):
    id: int
    created_at: datetime
    updated_at: datetime


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(CategoryBase):
    name: str | None = None
    category_type: CategoryType | None = None
