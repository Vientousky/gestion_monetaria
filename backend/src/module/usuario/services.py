import hmac
from datetime import timedelta
from uuid import UUID

from fastapi import HTTPException, status
from sqlmodel import Session, col, select

from src.core.security import generate_code, hash_code
from src.lib.now_utc import now_utc
from src.module.categoria.services import create_default_categories

from .model import LoginCode, User

CODE_DURATION = timedelta(minutes=10)
RESEND_COOLDOWN = timedelta(seconds=60)
MAX_ATTEMPTS = 5


def normalize(email: str) -> str:
    return email.strip().lower()


def create_anonymous(session: Session) -> User:
    user = User()
    session.add(user)
    session.flush()

    create_default_categories(session, user.id)

    session.commit()
    session.refresh(user)
    return user


def get_by_email(session: Session, email: str) -> User | None:
    return session.exec(select(User).where(User.email == email)).first()


def create_code(session: Session, email: str) -> str:
    """Genera y guarda un código. Devuelve el código en claro para enviarlo."""
    last = session.exec(
        select(LoginCode)
        .where(LoginCode.email == email)
        .order_by(col(LoginCode.created_at).desc())
    ).first()
    if last and now_utc() - last.created_at < RESEND_COOLDOWN:
        raise HTTPException(status.HTTP_429_TOO_MANY_REQUESTS, "Espera un momento")

    code = generate_code()
    session.add(
        LoginCode(
            email=email,
            code_hash=hash_code(email, code),
            expires_at=now_utc() + CODE_DURATION,
        )
    )
    session.commit()
    return code


def _consume_code(session: Session, email: str, code: str) -> None:
    """Valida el código y lo marca como usado. No hace commit del uso."""
    invalid = HTTPException(status.HTTP_400_BAD_REQUEST, "Código inválido o expirado")

    login = session.exec(
        select(LoginCode)
        .where(LoginCode.email == email, col(LoginCode.used).is_(False))
        .order_by(col(LoginCode.created_at).desc())
    ).first()

    if login is None or login.expires_at < now_utc() or login.attempts >= MAX_ATTEMPTS:
        raise invalid

    login.attempts += 1
    if not hmac.compare_digest(login.code_hash, hash_code(email, code.strip())):
        session.add(login)
        session.commit()  # guarda el intento fallido
        raise invalid

    login.used = True
    session.add(login)


def request_link_code(session: Session, user_id: UUID, email: str) -> str:
    existing = get_by_email(session, email)
    if existing and existing.id != user_id:
        raise HTTPException(status.HTTP_409_CONFLICT, "Ese email ya está en uso")
    return create_code(session, email)


def link_email(session: Session, user_id: UUID, email: str, code: str) -> User:
    _consume_code(session, email, code)

    existing = get_by_email(session, email)
    if existing and existing.id != user_id:
        raise HTTPException(status.HTTP_409_CONFLICT, "Ese email ya está en uso")

    user = session.get(User, user_id)
    if user is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Usuario no encontrado")

    user.email = email
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def login_with_code(session: Session, email: str, code: str) -> User:
    _consume_code(session, email, code)

    user = get_by_email(session, email)
    if user is None:
        session.commit()
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Código inválido o expirado")

    session.commit()
    return user
