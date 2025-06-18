from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class VideoCreate(BaseModel):
    title: Optional[str] = None  # 标题
    description: Optional[str] = None  # 描述
    video_url: Optional[str] = None  # 视频地址
    category_id: Optional[str] = None  # 分类
    poster_url: Optional[str] = None  # 封面地址
    type: Optional[str] = None  # 分类


class VideoUpdate(BaseModel):
    title: Optional[str] = None  # 标题
    description: Optional[str] = None  # 描述
    video_url: Optional[str] = None  # 视频地址
    category_id: Optional[str] = None  # 分类
    poster_url: Optional[str] = None  # 封面地址
    type: Optional[str] = None  # 分类