from fastapi import APIRouter, Depends

from src.dependencies.auth import get_current_user
from src.dependencies.user import get_user_service
from src.schemas.user import PasswordUpdate, UserRead, UserUpdate
from src.services.user import UserService

router = APIRouter(prefix="/users", tags=["User"])


@router.get("/", response_model=list[UserRead])
def get_users(
    user_service: UserService = Depends(get_user_service),
    current_user=Depends(get_current_user),
):
    return user_service.get_users(role=current_user.role)


@router.get("/me", response_model=UserRead)
def current_user(
    user_service: UserService = Depends(get_user_service),
    current_user=Depends(get_current_user),
):
    return user_service.get_user_by_id(user_id=current_user.id)


@router.delete("/me")
def deactivate_account(
    user_service: UserService = Depends(get_user_service),
    current_user=Depends(get_current_user),
):
    return user_service.deactivate_account(id=current_user.id)


@router.patch("/me", response_model=UserRead)
def update_user(
    user_update: UserUpdate,
    user_service: UserService = Depends(get_user_service),
    current_user=Depends(get_current_user),
):
    update_data = user_update.model_dump(exclude_unset=True)
    return user_service.update_user(user_id=current_user.id, update_data=update_data)


@router.patch("/me/password")
def change_password(
    password_data: PasswordUpdate,
    current_user=Depends(get_current_user),
    user_service: UserService = Depends(get_user_service),
):
    user_service.change_password(
        user_id=current_user.id, payload=password_data.model_dump()
    )
    return {"message": "Password updated successfully"}
