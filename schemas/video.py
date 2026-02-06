from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class VideoUpdate(BaseModel):
    title: Optional[str] = None  # 标题
    description: Optional[str] = None  # 描述
    video_url: Optional[str] = None  # 视频地址
    cover: Optional[str] = None  # 封面地址


class VideoCreate(BaseModel):
    title:Optional[str] = None  # 标题
    description: Optional[str] = None  # 描述
    video_url: Optional[str] = None  # 视频地址
    cover: Optional[str] = None  # 封面地址
    type: Optional[str] = None  # 分类
    add_date: Optional[datetime] = datetime.now()
    edit_date: Optional[datetime] = None
    view_count:Optional[int] = 0
    like_count:Optional[int] = 0  # 喜欢数
    dislike_count:Optional[int] = 0  # 不喜欢数
    
