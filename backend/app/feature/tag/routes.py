from fastapi import APIRouter, Depends, Query, Path
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
from uuid import UUID

from app.core import database
from app.core.schemas import error
from app.feature.tag import schemas, service
from app.feature.auth.deps import get_current_user
from app.feature.auth.schemas import UserResponse

pubtag_router = APIRouter(prefix="/api/tag")

@pubtag_router.post("/", response_model=None, responses={404: {"model": error.ErrorResponse}})
async def add_tag(note_id: Annotated[UUID, Query()], tag_name: str, db: AsyncSession = Depends(database.get_db)) -> None:
    note = await service.add_pubtag(db, note_id, tag_name)
    return

privtag_router = APIRouter(prefix="/api/privtag")

@privtag_router.post("/", response_model=None, responses={404: {"model": error.ErrorResponse}})
async def add_tag(note_id: Annotated[UUID, Query()], tag_name: str, user: UserResponse = Depends(get_current_user), db: AsyncSession = Depends(database.get_db)) -> None:
    note = await service.add_privtag(db, note_id, tag_name, user_id=user.id)
    return
