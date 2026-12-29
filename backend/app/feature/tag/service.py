from sqlalchemy.ext.asyncio import AsyncSession
from re import match
from collections import Counter
from uuid import UUID

from app.core import models
from app.feature.tag import repository, schemas, exceptions



async def add_pubtag(db: AsyncSession, note_id: UUID, tag_name: str, user_id: int | None = None) -> None:
    tag_id = await repository.get_tag_id(db, tag_name)
    if not tag_id:
        tag_id = await repository.insert_tag(db, tag_name)
    await repository.append_tag(db, note_id, tag_id)

async def add_privtag(db: AsyncSession, note_id: UUID, tag_name: str, user_id: UUID | None = None) -> None:
    tag_id = await repository.get_tag_id(db, tag_name)
    if not tag_id:
        tag_id = await repository.insert_tag(db, tag_name)
    await repository.append_priv_tag(db, note_id, tag_id, user_id)