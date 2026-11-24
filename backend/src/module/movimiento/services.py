from typing import Annotated
from uuid import UUID

from fastapi import HTTPException, Query
from sqlmodel import Session, col, func, select

from src.module.categoria import services as SR_CT
from src.module.categoria.model import Category, CategoryType

from .filters import MovementFilter, apply_movement_filters
from .model import BalanceSummary, Decimal, Movement, MovementCreate, MovementUpdate


def get_all(
    session: Session,
    user_id: UUID,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
    filters: MovementFilter | None = None,
):

    db_movement = (
        select(Movement)
        .join(Category)
        .where(Movement.user_id == user_id)
        .offset(offset)
        .limit(limit)
        .order_by(
            col(Movement.movement_date).desc(),
            col(Movement.id).desc(),
        )
    )

    if filters:
        db_movement = apply_movement_filters(
            db_movement,
            filters,
        )

    result = session.exec(db_movement).all()

    return result


def get_own(model_id: int, session: Session, user_id: UUID):
    movement = session.get(Movement, model_id)

    if movement is None or movement.user_id != user_id:
        raise HTTPException(status_code=404, detail="Movimiento no encontrado.")

    return movement


def get_balance(session: Session, user_id: UUID):
    db_movement = (
        select(Category.category_type, func.sum(Movement.amount))
        .join(Category)
        .where(Movement.user_id == user_id)
        .group_by(Category.category_type)
    )

    result = session.exec(db_movement).all()

    balance = dict(result)
    incomes = balance.get(CategoryType.income, Decimal("0.00"))
    expenses = balance.get(CategoryType.expense, Decimal("0.00"))

    return BalanceSummary(
        all_incomes=incomes,
        all_expenses=expenses,
        balance=incomes - expenses,
    )


def create(session: Session, model_create: MovementCreate, user_id: UUID):
    movement_category = model_create.category_id

    SR_CT.get_own(
        session=session,
        category_id=movement_category,
        user_id=user_id,
    )

    movement = Movement.model_validate(
        movement_category,
        update={"user_id": user_id},
    )

    session.add(movement)
    session.commit()
    session.refresh(movement)

    return movement


def update(
    model_id: int,
    model_update: MovementUpdate,
    session: Session,
    user_id: UUID,
):
    db_movement = session.get(Movement, model_id)

    if db_movement is None or db_movement.user_id != user_id:
        raise HTTPException(status_code=404, detail="Movimiento no encontrado")

    movement_data = model_update.model_dump(exclude_unset=True)

    if "category_id" in movement_data:
        category_id = movement_data["category_id"]

        if category_id is None:
            raise HTTPException(
                status_code=422, detail="El movimiento debe tener una categoría."
            )

        SR_CT.get_own(
            session=session,
            category_id=category_id,
            user_id=user_id,
        )

    db_movement.sqlmodel_update(movement_data)

    session.add(db_movement)
    session.commit()
    session.refresh(db_movement)

    return db_movement


def delete(model_id: int, session: Session, user_id: UUID):
    movement = session.get(Movement, model_id)

    if movement is None or movement.user_id != user_id:
        raise HTTPException(status_code=404, detail="Movimiento no encontrado.")

    session.delete(movement)
    session.commit()

    return {"ok": True}
