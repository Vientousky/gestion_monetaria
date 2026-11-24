from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from sqlmodel import DateTime, Field, Relationship, SQLModel

from src.lib.now_utc import now_utc
from src.module.categoria.model import Category


class MovementBase(SQLModel):
    name: str
    description: str | None = None
    amount: Decimal = Field(max_digits=12, decimal_places=2)
    movement_date: date


class Movement(MovementBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)

    category: Category = Relationship(back_populates="movements")
    category_id: int = Field(default=None, foreign_key="category.id")

    created_at: datetime = Field(
        default_factory=now_utc,
        sa_type=DateTime(timezone=True),
    )
    updated_at: datetime = Field(
        default_factory=now_utc,
        sa_type=DateTime(timezone=True),
        sa_column_kwargs={"onupdate": now_utc},
    )


class MovementPublic(MovementBase):
    id: int
    create_at: datetime
    update_at: datetime


class MovementCreate(MovementBase):
    user_id: UUID
    name: str
    description: str | None = None
    amount: Decimal
    movement_date: date = Field(default_factory=date.today)
    category_id: int


class MovementUpdate(MovementBase):
    name: str | None = None
    description: str | None = None
    amount: Decimal | None = None
    movement_date: date | None = None


class BalanceSummary(SQLModel):
    all_incomes: Decimal
    all_expenses: Decimal
    balance: Decimal
