"""User service layer"""

from fastapi import BackgroundTasks

from src.common.exceptions.service_custom_exception import ServiceCustomException
from src.common.utils.email import EmailSender
from src.enums.user import UserRole
from src.models.user import User
from src.repositories.user import UserRepository
from src.services.auth import AuthService


class UserService:
    def __init__(self, user_repo: UserRepository, auth_service: AuthService):
        """
        Initialize user service with a user repository and an authentication and authorization service
        """
        self.user_repo = user_repo
        self.auth_service = auth_service

    def get_users(self, role):
        """Retrieve all users from the database, allowed for admins only"""
        if role != UserRole.ADMIN.value:
            raise ServiceCustomException(
                "permission denied. Permission only allowed for admins"
            )
        return self.user_repo.get_all_users()

    def get_user_by_id(self, user_id):
        """Retrieve the information about the current user"""
        return self.user_repo.get_by_id(id=user_id)

    def get_user(self, username: str, password: str):
        """Get user by username and email to check if it exists"""
        user = self.user_repo.get_by_username(username)
        if not user or not self.auth_service.verify_password(
            password, user.password_hash
        ):
            raise ServiceCustomException("Invalid credentials")
        return user

    def create_user(self, data: dict):
        """Create new record for new registered users"""
        hashed_password = self.auth_service.hash_password(data.pop("password"))
        user = User(**data, password_hash=hashed_password)
        return self.user_repo.create(user)

    def authenticate_user(self, username: str, password: str):
        """Authenticate users trying to log in"""
        user = self.get_user(username, password)
        if not user.is_active:
            raise ServiceCustomException("Inactive account")
        return user

    def login(self, username: str, password: str):
        """User login by username and password"""
        user = self.authenticate_user(username, password)
        data = {"sub": str(user.id), "role": user.role}
        access_token = self.auth_service.create_access_token(data)
        refresh_token = self.auth_service.create_refresh_token(data)
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
        }

    def deactivate_account(self, id):
        """Deactivate the account of a logged in user"""
        user = self.get_user_by_id(id)
        self.user_repo.deactivate_account(user)
        return {"message": "Account deactivated successfully"}

    def request_account_reactivation(
        self,
        username: str,
        email: str,
        background_tasks: BackgroundTasks,
        email_sender: EmailSender,
    ):
        """Allow user to reactivate their deactivated accounts"""
        user = self.user_repo.get_by_username(username)
        if not user or user.email != email:
            raise ServiceCustomException("Invalid user credentials")
        if user.is_active:
            return {"message": "Account already active"}
        token = self.auth_service.create_reactivation_token({"sub": str(user.id)})

        # Use EmailSender via background task
        link = (
            f"http://localhost:8000/app/docs#/auth/confirm-reactivation?token={token}"
        )
        subject = "Reactivate Your Account"
        body = f"Click this link to reactivate your account: {link}"
        background_tasks.add_task(email_sender.send_email, email, subject, body)

        return {"message": "Reactivation link has been sent to your email"}

    def confirm_account_reactivation(self, token: str):
        """Confirm account reactivation by the reactivation token"""
        payload = self.auth_service.decode_token(token)
        if payload.get("scope") != "reactivate":
            raise ServiceCustomException("Invalid reactivation token")

        user = self.get_user_by_id(int(payload.get("sub")))
        self.user_repo.activate_account(user)
        return {"message": "Account reactivated successfully"}

    def change_password(self, user_id: int, payload: dict):
        """Allow logged in users to change their current password to a new password"""
        user = self.get_user_by_id(user_id)

        # Verify old password
        if not self.auth_service.verify_password(
            payload["old_password"], user.password_hash
        ):
            raise ServiceCustomException("Old password is incorrect")

        # Hash new password
        user.password_hash = self.auth_service.hash_password(payload["new_password"])

        return self.user_repo.save(user)

    def update_user(self, user_id: int, update_data: dict):
        """Allow logged in user to update the info of his account"""
        user = self.get_user_by_id(user_id)

        # restrict role update
        if "role" in update_data:
            raise ServiceCustomException("You cannot update your role")

        return self.user_repo.update_user(user, update_data)
