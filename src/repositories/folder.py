from sqlalchemy.orm import Session

from src.models.folder import Folder


class FolderRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_folders(self, owner_id: int, offset: int, limit: int):
        return (
            self.db.query(Folder)
            .filter(Folder.user_id == owner_id)
            .offset(offset)
            .limit(limit)
            .all()
        )

    def get_folder(self, folder_id: int, owner_id: int):
        return (
            self.db.query(Folder)
            .filter(Folder.id == folder_id, Folder.user_id == owner_id)
            .first()
        )

    def get_folder_by_title(self, title: str, owner_id: int):
        return (
            self.db.query(Folder)
            .filter(
                Folder.title == title,
                Folder.user_id == owner_id,
                Folder.is_deleted == False,
            )
            .first()
        )

    def create_folder(self, folder: Folder):
        self.db.add(folder)
        self.db.commit()
        self.db.refresh(folder)
        return folder

    def delete_folder(self, folder_id: int):
        folder = self.db.query(Folder).filter(Folder.id == folder_id).first()
        folder.is_deleted = True
        self.db.commit()
        self.db.refresh(folder)
        return True
