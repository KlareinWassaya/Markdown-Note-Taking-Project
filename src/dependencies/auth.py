from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from src.dependencies.user import auth_service, get_user_service
from src.services.user import UserService
from src.enums.user import UserRole

bearer_scheme = HTTPBearer()


def get_current_user(required_role: str = UserRole.USER.value):
    def dependency(
        creds: HTTPAuthorizationCredentials = Depends(bearer_scheme),
        user_service: UserService = Depends(get_user_service),
    ):
        if not creds or not creds.credentials:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authorization header missing or invalid",
                headers={"WWW-Authenticate": "Bearer"},
            )

        token = creds.credentials
        payload = auth_service.decode_token(token)
        user_id = payload.get("sub")
        user_role = payload.get("role")

        # enforce admin-only if required
        if required_role == UserRole.ADMIN.value and user_role != UserRole.ADMIN.value:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied. Admins only",
                headers={"WWW-Authenticate": "Bearer"},
            )

        user = user_service.user_repo.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found",
                headers={"WWW-Authenticate": "Bearer"},
            )

        return user

    return dependency
