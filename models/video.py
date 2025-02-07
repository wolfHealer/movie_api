from beanie import Document
from pydantic import BaseModel, Field


class Video(Document):
    title: str=Field(title="标题",description="标题",min_length=1,max_length=100)
    description: str = Field(title="描述",description="描述",min_length=1,max_length=100)
    video_url:str=Field(title="视频地址",description="视频地址",min_length=1,max_length=100)
    category:str = Field(title="分类",description="分类",min_length=1,max_length=100)
    poster_url:str = Field(title="封面地址",description="封面地址",min_length=1,max_length=100)

    class Config:
        schema_extra = {
            "example": {
                "title": "标题",
                "description": "描述",
                "video_url": "视频地址",
                "category": "分类",
                "poster_url": "封面地址"
            }
        }
    class Settings:
        name="video"


