from uuid import UUID

from fastapi import HTTPException, status
from sqlmodel import Session, col, select

from src.core.deps import UserIdDep
from src.module.movimiento.model import Movement

from .filters import CategoryFilter, apply_category_filters
from .model import Category, CategoryCreate, CategoryType, CategoryUpdate

# |-------------------------------|
# | VALIDACION PARA LAS CATEGORIA |
# |-------------------------------|
EXPENSE = CategoryType.expense
INCOME = CategoryType.income

DEFAULT_CATEGORIES = [
    ("Compra", EXPENSE),
    ("Alimento", EXPENSE),
    ("Teléfono", EXPENSE),
    ("Entretenimiento", EXPENSE),
    ("Educación", EXPENSE),
    ("Belleza", EXPENSE),
    ("Deportes", EXPENSE),
    ("Social", EXPENSE),
    ("Transporte", EXPENSE),
    ("Ropa", EXPENSE),
    ("Auto", EXPENSE),
    ("Bebidas", EXPENSE),
    ("Cigarrillos", EXPENSE),
    ("Electrónica", EXPENSE),
    ("Viajes", EXPENSE),
    ("Salud", EXPENSE),
    ("Mascotas", EXPENSE),
    ("Reparaciones", EXPENSE),
    ("Vivienda", EXPENSE),
    ("Hogar", EXPENSE),
    ("Regalos", EXPENSE),
    ("Donaciones", EXPENSE),
    ("Lotería", EXPENSE),
    ("Snacks", EXPENSE),
    ("Hijos", EXPENSE),
    ("Verduras", EXPENSE),
    ("Frutas", EXPENSE),
    ("Salario", INCOME),
    ("Inversiones", INCOME),
    ("Tiempo Parcial", INCOME),
    ("Bonificaciones", INCOME),
    ("OTROS", INCOME),
]


def __ensure_name_free(
    session: Session,
    user_id: UserIdDep,
    name: str,
    exclude_id: int | None = None,
) -> None:

    query = select(Category.id).where(
        Category.user_id == user_id,
        Category.name == name,
    )

    if exclude_id is not None:
        query = query.where(Category.id != exclude_id)

    if session.exec(query).first() is not None:
        raise HTTPException(status.HTTP_409_CONFLICT, "La categoría ya existe")


def __has_movements(
    session: Session,
    category_id: int,
) -> bool:

    has_movement = session.exec(
        select(Movement.id).where(Movement.category_id == category_id).limit(1)
    ).first()

    return has_movement is not None


# |-----------------------------------------------|
# | CONFIGURACION DE LOS SERVICIOS PARA Categoría |
# |-----------------------------------------------|


def get_all(
    session: Session,
    user_id: UUID,
    filters: CategoryFilter | None = None,
):

    db_category = (
        select(Category)
        .where(Category.user_id == user_id)
        .order_by(col(Category.name).desc())
    )

    if filters:
        db_category = apply_category_filters(db_category, filters)

    result = session.exec(db_category).all()

    return result


def get_own(
    session: Session,
    user_id: UserIdDep,
    category_id: int,
):
    db_category = session.get(Category, category_id)

    if db_category is None or db_category.user_id != user_id:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    return db_category


def create(
    model_create: CategoryCreate,
    session: Session,
    user_id: UUID,
):
    ct_up = model_create
    __ensure_name_free(session=session, user_id=user_id, name=ct_up.name)

    db_category = Category.model_validate(ct_up, update={"user_id": user_id})

    session.add(db_category)
    session.commit()
    session.refresh(db_category)

    return db_category


def create_default_categories(session: Session, user_id: UUID):
    categories = [
        Category(name=name, category_type=type, user_id=user_id)
        for name, type in DEFAULT_CATEGORIES
    ]

    session.add_all(categories)


def update(
    model_id: int,
    model_update: CategoryUpdate,
    session: Session,
    user_id: UUID,
):

    db_category = get_own(
        session=session,
        user_id=user_id,
        category_id=model_id,
    )

    if db_category is None or db_category.user_id != user_id:
        raise HTTPException(
            status_code=404, detail="Categoria actualizar no encontrada"
        )

    if model_update.name is not None:
        __ensure_name_free(
            session=session,
            user_id=user_id,
            name=model_update.name,
            exclude_id=model_id,
        )

        db_category.name = model_update.name

        session.add(db_category)
        session.commit()
        session.refresh(db_category)

    return db_category


def delete(
    session: Session,
    user_id: UUID,
    category_id: int,
):

    db_category = get_own(
        session=session,
        user_id=user_id,
        category_id=category_id,
    )

    if db_category is None or db_category.user_id != user_id:
        raise HTTPException(
            status_code=404, detail="Category hacer eliminada no fue encontrada."
        )

    if __has_movements(session, category_id):
        raise HTTPException(
            status_code=409,
            detail="La categoría tiene ingresos o gastos asociados",
        )

    session.delete(db_category)
    session.commit()

    return {"ok": True}
