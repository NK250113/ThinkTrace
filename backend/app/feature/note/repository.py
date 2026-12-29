from sqlalchemy import select, intersect, func
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from app.core import models


async def get_used_tags(db: AsyncSession, user_id: UUID) -> list[tuple[UUID, int]]:
    result = await db.execute(
        select(models.PubTags.tag_id, func.count(models.PubTags.note_id).label("count"))
        .join(models.Notes, models.Notes.id == models.PubTags.note_id)
        .where(models.Notes.author_id == user_id)
        .group_by(models.PubTags.tag_id)
    )
    return result.all()

async def get_used_priv_tags(db: AsyncSession, user_id: UUID) -> list[tuple[UUID, int]]:
    result = await db.execute(
        select(models.PrivTags.tag_id, func.count(models.PrivTags.note_id).label("count"))
        .where(models.PrivTags.user_id == user_id)
        .group_by(models.PrivTags.tag_id)
    )
    return result.all()

async def get_tag_name(db: AsyncSession, tag_id: UUID) -> str | None:
    result = await db.execute(select(models.Tags.tag).where(models.Tags.id == tag_id))
    return result.scalar_one_or_none()

async def get_note_by_id(db: AsyncSession, note_id: UUID) -> models.Notes | None:
    result = await db.execute(select(models.Notes).where(models.Notes.id == note_id))
    note = result.scalar_one_or_none()
    return note

async def search_notes(db: AsyncSession, tag_ids: list[UUID], user_id: UUID) -> list[models.Notes]:
    queries = [
        select(models.PubTags.note_id).where(models.PubTags.tag_id == tag)
        + select(models.PrivTags.note_id).where(
            models.PrivTags.user_id == user_id and models.PrivTags.tag_id == tag
        )
        for tag in tag_ids
    ]
    query = (
        select(models.Notes)
        .where(
            models.Notes.author_id == user_id,
            models.Notes.id.in_(intersect(*queries)),
        )
    )
    result = await db.execute(query)
    notes = result.scalars().all()
    return notes

async def get_note(db: AsyncSession, note_id: UUID) -> models.Notes | None:
    result = await db.execute(select(models.Notes).where(models.Notes.id == note_id))
    note = result.scalar_one_or_none()
    return note