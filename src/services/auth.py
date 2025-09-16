"""Authorization and authentication service"""

from datetime import datetime, timedelta, timezone

from jose import JWTError, jwt
from passlib.context import CryptContext

from src.common.exceptions.service_custom_exception import ServiceCustomException

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class AuthService:
    def __init__(
        self,
        secret_key: str,
        algorithm: str,
        access_token_expires_minutes: int,
        reactivation_token_expires_minutes: int,
        refresh_token_expires_days: int,
    ):
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.access_token_expires_minutes = access_token_expires_minutes
        self.reactivation_token_expires_minutes = reactivation_token_expires_minutes
        self.refresh_token_expires_days = refresh_token_expires_days

    def hash_password(self, password: str):
        """Return a hashed version of the password"""
        return pwd_context.hash(password)

    def verify_password(self, plain_password: str, hashed_password: str):
        """Verify a hashed password matches a stored hashed password"""
        return pwd_context.verify(plain_password, hashed_password)

    # Create access Token
    def create_access_token(self, data: dict):
        """Create an access token for a user to authorize his account"""
        to_encode = data.copy()
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=self.access_token_expires_minutes
        )
        to_encode.update(
            {"exp": expire, "scope": "access_token", "role": data.get("role")}
        )
        return jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)

    def create_refresh_token(self, data: dict):
        """Create a refresh token to regenrate a new access token when the old expires"""
        to_encode = data.copy()
        expire = datetime.now(timezone.utc) + timedelta(
            days=self.refresh_token_expires_days
        )
        to_encode.update({"exp": expire, "scope": "refresh_token"})
        return jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)

    # decode Token
    def decode_token(self, token: str):
        """Decode a token to verify it is valid"""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except JWTError:
            raise ServiceCustomException("Invalid token")

    def refresh(self, refresh_token: str):
        """Generate a new access token for a logged in user"""
        payload = self.decode_token(refresh_token)
        if payload.get("scope") != "refresh_token":
            raise ServiceCustomException("Invalid refresh token")
        user_id = payload.get("sub")
        role = payload.get("role")  # carry over the role
        new_access_token = self.create_access_token({"sub": user_id, "role": role})
        return {"access_token": new_access_token, "token_type": "bearer"}

    # create account reactivation Token
    def create_reactivation_token(self, data: dict):
        """Create a token for reactivating a user's account"""
        to_encode = data.copy()
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=self.reactivation_token_expires_minutes
        )
        to_encode.update(
            {"exp": expire, "scope": "reactivate", "role": data.get("role")}
        )
        return jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
