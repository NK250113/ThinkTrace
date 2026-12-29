from sqlalchemy import select, intersect, func
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from app.core import models

async def get_tag_id(db: AsyncSession, tag_name: str) -> UUID | None:
    result = await db.execute(select(models.Tags.id).where(models.Tags.tag == tag_name))
    return result.scalar_one_or_none()

async def insert_tag(db: AsyncSession, tag_name: str) -> UUID:
    tag = models.Tags(tag=tag_name)
    db.add(tag)
    await db.commit()
    await db.refresh(tag)
    return tag.id

async def append_tag(db: AsyncSession, note_id: UUID, tag_id: UUID) -> None:
    note_tag = models.PubTags(note_id=note_id, tag_id=tag_id, is_public=True)
    db.add(note_tag)
    await db.commit()

async def append_priv_tag(db: AsyncSession, note_id: UUID, tag_id: UUID, user_id: UUID) -> None:
    note_tag = models.PrivTags(note_id=note_id, tag_id=tag_id, user_id=user_id)
    db.add(note_tag)
    await db.commit()