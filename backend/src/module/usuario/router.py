from fastapi import APIRouter, BackgroundTasks, status

from src.core.deps import SessionDep, UserIdDep
from src.core.emails import send_login_code
from src.core.security import create_access_token

from . import services
from .schemas import CodeVerify, EmailRequest, TokenResponse, UserPublic

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post(
    "/anonymous", response_model=TokenResponse, status_code=status.HTTP_201_CREATED
)
def create_anonymous_user(session: SessionDep):
    """Crea un usuario anónimo y devuelve su token."""
    user = services.create_anonymous(session)
    return TokenResponse(access_token=create_access_token(user.id))


# --- Vincular email a mi usuario actual (requiere token) ---
@router.post("/link-email/request", status_code=status.HTTP_202_ACCEPTED)
def link_email_request(
    data: EmailRequest,
    session: SessionDep,
    user_id: UserIdDep,
    background: BackgroundTasks,
):
    email = services.normalize(data.email)
    code = services.request_link_code(session, user_id, email)
    background.add_task(send_login_code, email, code)
    return {"detail": "Código enviado"}


@router.post("/link-email/verify", response_model=UserPublic)
def link_email_verify(data: CodeVerify, session: SessionDep, user_id: UserIdDep):
    return services.link_email(
        session, user_id, services.normalize(data.email), data.code
    )


# --- Recuperar cuenta en otro dispositivo (sin token) ---
@router.post("/request-code", status_code=status.HTTP_202_ACCEPTED)
def request_code(data: EmailRequest, session: SessionDep, background: BackgroundTasks):
    email = services.normalize(data.email)
    # Solo se envía si el email existe, pero la respuesta es siempre la misma
    if services.get_by_email(session, email):
        code = services.create_code(session, email)
        background.add_task(send_login_code, email, code)
    return {"detail": "Si el email está registrado, recibirás un código"}


@router.post("/verify-code", response_model=TokenResponse)
def verify_code(data: CodeVerify, session: SessionDep):
    user = services.login_with_code(session, services.normalize(data.email), data.code)
    return TokenResponse(access_token=create_access_token(user.id))
