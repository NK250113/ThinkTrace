from pydantic import BaseModel
import datetime

from app.core import models


# リクエスト



# レスポンス

class TagInfo(BaseModel):
    id: int
    name: str
    count: int
