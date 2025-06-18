from datetime import datetime
from typing import Optional
from beanie import Document


class Video(Document):
    title: Optional[str] = None  # 标题
    description: Optional[str] = None  # 描述
    video_url: Optional[str] = None  # 视频地址
    category_id: Optional[str] = None  # 分类
    poster_url: Optional[str] = None  # 封面地址
    type: Optional[str] = None  # 分类
    add_date: Optional[datetime] = datetime.now()
    edit_date: Optional[datetime] = None
    view_count:Optional[int] = None  # 观看数
    like_count:Optional[int] = None  # 喜欢数
    dislike_count:Optional[int] = None  # 不喜欢数
    class Settings:
        name = "video"


