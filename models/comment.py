from beanie import Document
from pydantic import BaseModel, Field
from datetime import datetime


class Comment(Document):
    user_id: str
    comment: str = Field('',title="评论")
    add_date: datetime = datetime.now()
    class Config:
        schema_extra = {
            "example": {
                "user_id": "1",
                "comment": "评论内容",
                "add_date": "2021-01-01 00:00:00"
            }
        }
    class Settings:
        name = "comment"


