from pydantic import BeforeValidator, BaseModel, ConfigDict
from typing import Annotated
from uuid import UUID

from app.core import models
from app.core.schemas import security as core_schemas
from app.domain.user.schemas import UserName, Email
from app.feature.auth import exceptions


def validate_password(value: str) -> str:
    if len(value) < 8:
        raise exceptions.PasswordTooShortError()
    elif len(value) > 64:
        raise exceptions.PasswordTooLongError()
    return value
RawPassword = Annotated[
    str,
    BeforeValidator(validate_password),
]


class sendUserCreate(BaseModel):
    email: Email

class UserCreate(BaseModel):
    name: UserName
    email: Email
    password: RawPassword
    # User(**user_create.model_dump())で変換

class UserLogin(BaseModel):
    email: Email
    password: RawPassword

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    # UserResponse.model_validate(user)で変換

    name: UserName
    email: Email

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str

class Message(BaseModel):
    message: str