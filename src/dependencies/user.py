from fastapi import Depends
from sqlalchemy.orm import Session

from src.common.db.connection import get_db
from src.config.settings import (
    ACCESS_TOKEN_MINUTES,
    ALGORITHM,
    REACTIVATION_TOKEN_MINUTES,
    REFRESH_TOKEN_DAYS,
    SECRET_KEY,
)
from src.repositories.user import UserRepository
from src.services.auth import AuthService
from src.services.user import UserService

auth_service = AuthService(
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_MINUTES,
    REACTIVATION_TOKEN_MINUTES,
    REFRESH_TOKEN_DAYS,
)


def get_user_service(db: Session = Depends(get_db)):
    repo = UserRepository(db)

    return UserService(repo, auth_service)
