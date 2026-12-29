from typing import Annotated
from pydantic import BeforeValidator, EmailStr
from re import fullmatch

from app.domain.user import exceptions

def validate_username(value: str) -> str:
    if len(value) > 20:
        raise exceptions.UsernameTooLongError()
    return value

UserName = Annotated[
    str,
    BeforeValidator(validate_username),
]

def validate_email(value: str) -> str:
    if fullmatch(r"[^@]+@[^@]+\.[^@]+", value) is None:
        raise exceptions.InvalidEmailFormatError()
    return value

Email = Annotated[
    EmailStr,
    BeforeValidator(validate_email),
]