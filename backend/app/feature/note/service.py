from sqlalchemy.ext.asyncio import AsyncSession
from re import match
from collections import Counter

from app.core import models
from app.feature.note import repository, schemas, exceptions


async def load_note_display(db: AsyncSession, user_id: int) -> list[schemas.TagInfo]:
    tags = await repository.get_used_tags(db, user_id=user_id)
    tags = {id: schemas.TagInfo(id=tag_id, name=await repository.get_tag_name(db, tag_id), count=count) for tag_id, count in tags}
    priv_tags = await repository.get_used_priv_tags(db, user_id=user_id)
    for tag_id, count in priv_tags:
        cur = tags.get(tag_id, schemas.TagInfo(id=tag_id, name=await repository.get_tag_name(db, tag_id), count=0))
        cur.count += count
        tags[tag_id] = cur
    return tags.values()

async def search_notes(db: AsyncSession, tags: list[int], user_id: int) -> list[schemas.NoteInfo]:
    notes = await repository.search_notes(db, tags, user_id)
    return [schemas.NoteInfo.model_validate(note) for note in notes]

async def load_note(db: AsyncSession, user_id: int, note_id: int) -> schemas.NoteAllInfo:
    note = schemas.NoteAllInfo.model_validate(await repository.get_note_by_id(db, note_id))
    if not note:
        raise exceptions.NoteNotFoundError(note_id)
    note.tags = {tag_id: await repository.get_tag_name(db, tag_id) for tag_id in await repository.get_used_tags(db, user_id)}
    note.priv_tags = {tag_id: await repository.get_tag_name(db, tag_id) for tag_id in await repository.get_used_priv_tags(db, user_id)}
    temp = await repository.get_note(db, note_id)
    note.content = temp.content if temp else {}
    return note

'''
async def commit_note(db: AsyncSession, user_id: int, note: schemas.NoteContent, commit_name: str) -> schemas.failureCommitLines:
    get_note = await repository.get_note_by_id(db, note.note_id)
    if not get_note:
        raise exceptions.NoteNotFoundError(note.note_id)
    return await repository.commit_note(db, note.note_id, commit_name, note.lines)
'''