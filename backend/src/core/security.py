import hashlib
import hmac
import secrets
from datetime import timedelta
from uuid import UUID

import jwt

from src.lib.now_utc import now_utc

from .settings import setting


def create_access_token(user_id: UUID) -> str:
    now = now_utc()
    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + timedelta(days=setting.jwt_expire_days),
    }

    return jwt.encode(
        payload,
        setting.jwt_secret,
        algorithm=setting.jwt_algorithm,
    )


def decode_access_token(token: str) -> UUID:
    payload = jwt.decode(
        token,
        setting.jwt_secret,
        algorithms=[setting.jwt_algorithm],
    )

    return UUID(payload["sub"])


def generate_code() -> str:
    return f"{secrets.randbelow(1_000_000):06d}"


def hash_code(email: str, code: str) -> str:
    return hmac.new(
        setting.jwt_secret.encode(),
        f"{email}:{code}".encode(),
        hashlib.sha256,
    ).hexdigest()
