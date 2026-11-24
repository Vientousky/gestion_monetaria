from datetime import datetime
from uuid import UUID, uuid4

from sqlmodel import DateTime, Field, SQLModel

from src.lib.now_utc import now_utc


class User(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    email: str | None = Field(default=None, unique=True, index=True)
    created_at: datetime = Field(
        default_factory=now_utc,
        sa_type=DateTime(timezone=True),
    )


class LoginCode(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(index=True)
    code_hash: str
    expires_at: datetime = Field(sa_type=DateTime(timezone=True))
    attempts: int = 0
    used: bool = False
    created_at: datetime = Field(
        default_factory=now_utc,
        sa_type=DateTime(timezone=True),
    )
