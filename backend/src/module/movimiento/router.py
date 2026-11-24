from fastapi import APIRouter

from src.core.deps import SessionDep, UserIdDep

from .filters import MovementBalanceFilter, MovementFiltersDep
from .model import MovementCreate, MovementPublic, MovementUpdate
from .services import create, delete, get_all, get_balance, get_own, update

router = APIRouter(prefix="/movimiento", tags=["Movimiento"])


@router.get("", response_model=list[MovementPublic])
def read_movements(
    session: SessionDep,
    user_id: UserIdDep,
    filters: MovementFiltersDep,
):
    return get_all(
        session=session,
        user_id=user_id,
        filters=filters,
    )


@router.get("/balance", response_model=MovementBalanceFilter)
def read_balance(session: SessionDep, user_id: UserIdDep):
    return get_balance(
        session=session,
        user_id=user_id,
    )


@router.get("/{movimiento_id}", response_model=MovementPublic)
def read_movement(
    session: SessionDep,
    user_id: UserIdDep,
    movimiento_id: int,
):
    return get_own(
        model_id=movimiento_id,
        session=session,
        user_id=user_id,
    )


@router.post("", response_model=MovementPublic)
def create_movement(
    movement: MovementCreate,
    session: SessionDep,
    user_id: UserIdDep,
):
    return create(
        session=session,
        model_create=movement,
        user_id=user_id,
    )


@router.patch("/{movimiento_id}", response_model=MovementPublic)
def update_movement(
    movimiento_id: int,
    movement: MovementUpdate,
    session: SessionDep,
    user_id: UserIdDep,
):
    return update(
        model_id=movimiento_id,
        model_update=movement,
        session=session,
        user_id=user_id,
    )


@router.delete("/{movimiento_id}")
def delete_amount(movimiento_id: int, session: SessionDep, user_id: UserIdDep):
    return delete(
        model_id=movimiento_id,
        session=session,
        user_id=user_id,
    )
