from fastapi import APIRouter, BackgroundTasks, Depends
from fastapi.security import OAuth2PasswordRequestForm

from src.dependencies.email import get_email_sender
from src.dependencies.user import auth_service, get_user_service
from src.schemas.user import RefreshRequest, RefreshResponse, TokenResponse, UserCreate
from src.services.user import UserService

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=dict)
def register(data: UserCreate, auth_service: UserService = Depends(get_user_service)):
    user = auth_service.create_user(data.model_dump())
    return {"message": "User created successfully", "user_id": user.id}


@router.post("/login", response_model=TokenResponse)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    user_service: UserService = Depends(get_user_service),
):
    return user_service.login(form_data.username, form_data.password)


@router.post("/refresh", response_model=RefreshResponse)
def refresh(data: RefreshRequest):
    return auth_service.refresh(data.refresh_token)


@router.post("/account-reactivation")
def request_account_reactivation(
    username: str,
    email: str,
    background_tasks: BackgroundTasks,
    user_service: UserService = Depends(get_user_service),
    email_sender=Depends(get_email_sender),
):
    return user_service.request_account_reactivation(
        username, email, background_tasks, email_sender
    )


@router.get("/confirm-reactivation")
def confirm_reactivation(
    token: str, user_service: UserService = Depends(get_user_service)
):
    return user_service.confirm_account_reactivation(token)
