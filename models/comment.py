from typing import Optional
from beanie import Document
from datetime import datetime


class Comment(Document):
    user_id: Optional[str] = None
    comment: Optional[str] = None   # 评论
    add_date: Optional[datetime] = datetime.now()   # 创建时间
    class Settings:
        name = "comment"


