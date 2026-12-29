from pydantic import BaseModel
import datetime

from app.core import models


# リクエスト

class NoteContent(BaseModel):
    note_id: int
    content: dict

# レスポンス

class TagInfo(BaseModel):
    id: int
    name: str
    count: int

class NoteAllInfo(BaseModel):
    id: int
    name: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    tags: dict[int, str]
    priv_tags: dict[int, str]
    content: dict
    def create(self, note: models.Notes | None = None):
        if note is not None:
            self.id = note.id
            self.name = note.name
            self.created_at = note.created_at
            self.updated_at = note.updated_at
            return self

class NoteInfo(BaseModel):
    id: int
    name: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    def create(self, note: models.Notes | None = None):
        if note is not None:
            self.id = note.id
            self.name = note.name
            self.created_at = note.created_at
            self.updated_at = note.updated_at

            return self

class failureCommitLines(BaseModel):
    failed_lines: list[dict]