from sqlalchemy.orm import Session

from src.models.history import History


class HistoryRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_version(self, version_id: int, note_id: int):
        return (
            self.db.query(History)
            .filter(History.id == version_id, History.note_id == note_id)
            .first()
        )

    def get_all_versions(self, note_id: int, limit: int, offset: int):
        return (
            self.db.query(History)
            .filter(History.note_id == note_id)
            .limit(limit)
            .offset(offset)
            .all()
        )

    def create_version(self, note_data: dict, note_id: int):
        new_version = History(
            content=note_data["content"],
            note_id=note_id,
        )
        self.db.add(new_version)
        self.db.commit()
        self.db.refresh(new_version)

        return new_version
