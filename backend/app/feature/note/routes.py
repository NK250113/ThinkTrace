from fastapi import APIRouter, Depends, Query, Path
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
from uuid import UUID

from app.core import database
from app.core.schemas import error
from app.feature.note import schemas, service
from app.feature.auth.deps import get_current_user
from app.feature.auth.schemas import UserResponse

router = APIRouter(prefix="/api/note")

@router.get("/load", response_model=list[schemas.TagInfo], responses={404: {"model": error.ErrorResponse}})
async def load_note_display(user: UserResponse = Depends(get_current_user), db: AsyncSession = Depends(database.get_db)) -> list[schemas.TagInfo]:
    tags = await service.load_note_display(db, user_id=user.id)
    return tags

@router.get("/search",
            response_model=list[schemas.NoteInfo],
            responses={}
)
async def search_notes(
    tags: Annotated[list[UUID], Query()],
    user: Annotated[UserResponse, Depends(get_current_user)],
    db: Annotated[AsyncSession, Depends(database.get_db)]
) -> list[schemas.NoteInfo]:
    notes = await service.search_notes(db, tags, user_id=user.id)
    return notes

@router.get("/{note_id}",
            response_model=schemas.NoteAllInfo,
            responses={404: {"model": error.ErrorResponse}}
)
async def load_note(
    note_id: Annotated[UUID, Path(gt=0)],
    user: UserResponse = Depends(get_current_user),
    db: AsyncSession = Depends(database.get_db)
) -> schemas.NoteAllInfo:
    note = await service.load_note(db, user_id=user.id, note_id=note_id)
    return note

@router.post("/{note_id}/commit",
             response_model=schemas.failureCommitLines,
             responses={404: {"model": error.ErrorResponse}}
)
async def commit_note(
    note: schemas.NoteContent,
    commit_name: str,
    user: UserResponse = Depends(get_current_user),
    db: AsyncSession = Depends(database.get_db)
) -> schemas.failureCommitLines:
    note = await service.commit_note(db, user_id=user.id, note=note, commit_name=commit_name)
    return note