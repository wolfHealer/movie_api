# app/api/v1/video.py
from fastapi import APIRouter, HTTPException, Query, Path, Depends, status
from fastapi.encoders import jsonable_encoder
from pymongo import DESCENDING
from typing import List, Optional
from datetime import datetime
import uuid

from models import Video, Comment
from schemas.video import VideoCreate, VideoUpdate

video_router = APIRouter()


@video_router.get("/videos", description="获取视频列表")
async def get_videos(
        type: Optional[str] = Query(None,description="视频类型"),
        categories: Optional[List[str]] = Query(None,description="视频分类"),
        search: Optional[str] = Query(None,description="搜索关键字"),
        skip: int = 0,
        limit: int = 20,
        sort_order: str = "desc",
        sort_by:str = "add_date"
):
    # 构建查询条件
    query = {}
    if type:
        query["type"] = type
    if categories:
        query["category_id"] = {"$in": categories}
    if search:
        query["$or"] = [
            {"title": {"$regex": search, "$options": "i"}},
            {"description": {"$regex": search, "$options": "i"}}
        ]
    # 设置排序
    sort = [(sort_by, DESCENDING if sort_order == "desc" else 1)]
    # 执行查询
    videos = await Video.find(query).sort(sort).skip(skip).limit(limit).to_list()
    return videos



@video_router.get("/videos/{video_id}",description="获取单个视频详情")
async def get_video(video_id: str):
    video = await Video.find_one({"_id": video_id})
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    # 更新浏览量
    await Video.update_one(
        {"_id": video_id},
        {"$inc": {"view_count": 1}}
    )

    return video


@video_router.post("/videos", status_code=status.HTTP_201_CREATED,description="创建视频")
async def create_video(video: VideoCreate):

    video_data = await Video(
        title=video.title,
        description=video.description,
        type=video.type,
        category_id=video.category_id,
        poster_url=video.poster_url,
        video_url=video.video_url,
        add_date=datetime.now(),
        view_count=0,
        like_count=0,
        dislike_count=0,
    ).create()
    if video_data:
        return await Video.find_one({"_id":video_data.id})
    raise HTTPException(status_code=500, detail="Failed to create video")


@video_router.put("/videos/{video_id}",description="更新视频")
async def update_video(video_id: str,update_video: VideoUpdate):
    # 检查视频是否存在
    existing_video = await Video.get(video_id)
    if not existing_video:
        raise HTTPException(status_code=404, detail="Video not found")

    # 更新数据
    video_data = existing_video.model_dump()

    # 排除空值
    update_data = {k: v for k, v in update_video.items() if v is not None}

    # 执行更新
    result = await Video.update_one(
        {"_id": video_id},
        {"$set": update_data}
    )

    if result.modified_count:
        return await Video.find_one({"_id": video_id})

    return existing_video


# 删除视频
@video_router.delete("/videos/{video_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_video(
        video_id: str
):
    # 检查视频是否存在
    existing_video = await Video.find_one({"_id": video_id})
    if not existing_video:
        raise HTTPException(status_code=404, detail="Video not found")

    # 删除视频
    await Video.delete_one({"_id": video_id})

    # 同时删除相关评论
    await Comment.delete_many({"video_id": video_id})

    return None