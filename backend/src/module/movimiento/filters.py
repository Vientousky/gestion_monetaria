from datetime import date
from decimal import Decimal
from typing import Annotated, Any, Self

from fastapi import Query
from pydantic import model_validator
from sqlmodel import SQLModel, col

from src.module.categoria.model import Category, CategoryType

from .model import Movement


class MovementFilter(SQLModel):
    type: CategoryType | None = None
    search: str | None = None
    category_id: int | None = None
    date_from: date | None = None
    date_to: date | None = None

    @model_validator(mode="after")
    def check_range(self) -> Self:
        if self.date_from and self.date_to and self.date_from > self.date_to:
            raise ValueError("Date_from no puede ser mayor que date_to")
        return self


class MovementBalanceFilter(SQLModel):
    all_incomes: Decimal
    all_expenses: Decimal
    balance: Decimal


MovementFiltersDep = Annotated[MovementFilter, Query()]


def apply_movement_filters(query: Any, filter: MovementFilter):

    if filter.type is not None:
        query = query.where(Category.category_type == filter.type)
    if filter.search:
        query = query.where(col(Movement.name).ilike(f"%{filter.search}%"))
    if filter.category_id is not None:
        query = query.where(Movement.category_id == filter.category_id)
    if filter.date_from:
        query = query.where(Movement.movement_date >= filter.date_from)
    if filter.date_to:
        query = query.where(Movement.movement_date <= filter.date_to)

    return query
