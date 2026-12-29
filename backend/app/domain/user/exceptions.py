from fastapi import status
from app.core.schemas.error import ApplicationError

class UsernameTooLongError(ApplicationError):
    status_code=status.HTTP_422_UNPROCESSABLE_CONTENT
    code = "USERNAME_TOO_LONG"
    message = "Usernames must be 20 characters or fewer"

class InvalidEmailFormatError(ApplicationError):
    status_code=status.HTTP_422_UNPROCESSABLE_CONTENT
    code = "INVALID_EMAIL_FORMAT"
    message = "The email address is not in a valid format."

ERRORS = [
    UsernameTooLongError,
    InvalidEmailFormatError,
]