from pydantic import BaseModel, ConfigDict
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
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    tags: dict[int, str]
    priv_tags: dict[int, str]
    content: dict

class NoteInfo(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    created_at: datetime.datetime
    updated_at: datetime.datetime

class failureCommitLines(BaseModel):
    failed_lines: list[dict]