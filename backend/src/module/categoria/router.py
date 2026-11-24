from fastapi import APIRouter

from src.core.deps import SessionDep, UserIdDep

from .filters import CategoryFilterDep
from .model import CategoryCreate, CategoryPublic, CategoryUpdate
from .services import create, delete, get_all, get_own, update

router = APIRouter(prefix="/categoria", tags=["categoria"])


@router.get("", response_model=list[CategoryPublic])
def read_categories(
    session: SessionDep,
    user_id: UserIdDep,
    filters: CategoryFilterDep,
):

    return get_all(
        session=session,
        user_id=user_id,
        filters=filters,
    )


@router.get("/{category_id}", response_model=CategoryPublic)
def read_category(
    session: SessionDep,
    user_id: UserIdDep,
    category_id: int,
):

    return get_own(
        session=session,
        user_id=user_id,
        category_id=category_id,
    )


@router.post("", response_model=CategoryPublic, status_code=201)
def create_category(
    category: CategoryCreate,
    session: SessionDep,
    user_id: UserIdDep,
):

    return create(
        model_create=category,
        session=session,
        user_id=user_id,
    )


@router.patch("/{category_id}", response_model=CategoryPublic)
def update_category(
    session: SessionDep,
    category: CategoryUpdate,
    user_id: UserIdDep,
    category_id: int,
):
    return update(
        model_id=category_id,
        model_update=category,
        session=session,
        user_id=user_id,
    )


@router.delete("/{category_id}", status_code=204)
def delete_category(
    session: SessionDep,
    user_id: UserIdDep,
    category_id: int,
):
    delete(
        session=session,
        user_id=user_id,
        category_id=category_id,
    )
