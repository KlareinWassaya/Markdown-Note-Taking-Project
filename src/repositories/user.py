from sqlalchemy.orm import Session

from src.models.user import User


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def save(self, user: User):
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def get_all_users(self, offset: int, limit: int):
        return self.db.query(User).offset(offset).limit(limit).all()

    def get_by_username(self, username: str):
        return self.db.query(User).filter(User.username == username).first()

    def get_by_id(self, id: int):
        return self.db.query(User).filter(User.id == id).first()

    def create(self, user: User):
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def deactivate_account(self, user: User):
        user.is_active = False
        self.db.commit()
        self.db.refresh(user)
        return True

    def activate_account(self, user: User):
        user.is_active = True
        self.db.commit()
        self.db.refresh(user)
        return True

    def update_user(self, user: User, update_data: dict):
        for field, value in update_data.items():
            setattr(user, field, value)

        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user
