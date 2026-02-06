from beanie import Document
from typing import Optional
from datetime import datetime



class Comment(Document):
    content: Optional[str] = None # 评论内容
    video_id: Optional[str] = None # 视频id
    user_id: Optional[str] = None # 用户id
    add_date: Optional[datetime] = datetime.now() # 创建时间
    likes: Optional[int] = 0 # 点赞数
    dislikes: Optional[int] = 0 # 点踩数

    class Settings:
        name = "comment"

