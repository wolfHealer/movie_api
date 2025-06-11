# app/api/v1/video.py
from fastapi import APIRouter, HTTPException, Query, Path, Depends, status
from fastapi.encoders import jsonable_encoder
from pymongo import DESCENDING
from typing import List, Optional
from datetime import datetime
import uuid

from app.db.mongodb import get_database
from app.models.video import Video, VideoBase, VideoType
from app.schemas.video import VideoCreate, VideoUpdate, VideoFilter

router = APIRouter()


# 获取视频列表
@router.get("/", response_model=List[Video])
async def get_videos(
        db=Depends(get_database),
        filter: VideoFilter = Depends(),
        skip: int = 0,
        limit: int = 20,
        sort_by: str = "created_at",
        sort_order: str = "desc"
):
    # 构建查询条件
    query = {}
    if filter.type:
        query["type"] = filter.type
    if filter.categories:
        query["categories"] = {"$in": filter.categories}
    if filter.search:
        query["$or"] = [
            {"title": {"$regex": filter.search, "$options": "i"}},
            {"description": {"$regex": filter.search, "$options": "i"}}
        ]

    # 设置排序
    sort = [(sort_by, DESCENDING if sort_order == "desc" else 1)]

    # 执行查询
    cursor = db.videos.find(query).sort(sort).skip(skip).limit(limit)
    videos = await cursor.to_list(limit)

    return videos


# 获取单个视频详情
@router.get("/{video_id}", response_model=Video)
async def get_video(
        video_id: str = Path(..., description="视频ID"),
        db=Depends(get_database)
):
    video = await db.videos.find_one({"_id": video_id})
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    # 更新浏览量
    await db.videos.update_one(
        {"_id": video_id},
        {"$inc": {"view_count": 1}}
    )

    return video


# 创建视频
@router.post("/", response_model=Video, status_code=status.HTTP_201_CREATED)
async def create_video(
        video: VideoCreate,
        db=Depends(get_database)
):
    # 生成唯一ID
    video_id = str(uuid.uuid4())

    # 转换为数据库格式
    video_data = jsonable_encoder(video)
    video_data["_id"] = video_id
    video_data["created_at"] = datetime.now()
    video_data["updated_at"] = datetime.now()

    # 插入数据库
    result = await db.videos.insert_one(video_data)

    if result.inserted_id:
        return await db.videos.find_one({"_id": video_id})

    raise HTTPException(status_code=500, detail="Failed to create video")


# 更新视频
@router.put("/{video_id}", response_model=Video)
async def update_video(
        video_id: str = Path(..., description="视频ID"),
        video: VideoUpdate = Depends(),
        db=Depends(get_database)
):
    # 检查视频是否存在
    existing_video = await db.videos.find_one({"_id": video_id})
    if not existing_video:
        raise HTTPException(status_code=404, detail="Video not found")

    # 更新数据
    video_data = jsonable_encoder(video)
    video_data["updated_at"] = datetime.now()

    # 排除空值
    update_data = {k: v for k, v in video_data.items() if v is not None}

    # 执行更新
    result = await db.videos.update_one(
        {"_id": video_id},
        {"$set": update_data}
    )

    if result.modified_count:
        return await db.videos.find_one({"_id": video_id})

    return existing_video


# 删除视频
@router.delete("/{video_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_video(
        video_id: str = Path(..., description="视频ID"),
        db=Depends(get_database)
):
    # 检查视频是否存在
    existing_video = await db.videos.find_one({"_id": video_id})
    if not existing_video:
        raise HTTPException(status_code=404, detail="Video not found")

    # 删除视频
    await db.videos.delete_one({"_id": video_id})

    # 同时删除相关评论
    await db.comments.delete_many({"video_id": video_id})

    return None