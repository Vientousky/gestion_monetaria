from typing import Annotated, Any

from fastapi import Query
from sqlmodel import SQLModel

from src.module.categoria.model import Category, CategoryType


class CategoryFilter(SQLModel):
    type: CategoryType | None = None


CategoryFilterDep = Annotated[CategoryFilter, Query()]


def apply_category_filters(query: Any, filter: CategoryFilter):

    if filter.type is not None:
        query = query.where(Category.category_type == filter.type)

    return query
