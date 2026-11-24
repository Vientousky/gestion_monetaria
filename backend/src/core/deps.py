from typing import Annotated
from uuid import UUID

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlmodel import Session

from src.module.usuario.model import User

from .database import get_session
from .security import decode_access_token

bearer = HTTPBearer()

SessionDep = Annotated[Session, Depends(get_session)]


def get_current_user_id(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(bearer)],
    session: Annotated[SessionDep, Depends(get_session)],
) -> UUID:
    try:
        user_id = decode_access_token(credentials.credentials)
    except (jwt.InvalidTokenError, ValueError, KeyError):
        raise HTTPException(
            status_code=401,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"},
        ) from None

    if session.get(User, user_id) is None:
        raise HTTPException(status_code=401, detail="Usuario no existe")

    return user_id


UserIdDep = Annotated[UUID, Depends(get_current_user_id)]

__all__ = ["SessionDep", "UserIdDep"]
