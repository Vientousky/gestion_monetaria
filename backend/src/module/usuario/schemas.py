from uuid import UUID

from pydantic import EmailStr
from sqlmodel import SQLModel


class TokenResponse(SQLModel):
    access_token: str
    token_type: str = "bearer"


class EmailRequest(SQLModel):
    email: EmailStr


class CodeVerify(SQLModel):
    email: EmailStr
    code: str


class UserPublic(SQLModel):
    id: UUID
    email: str | None
