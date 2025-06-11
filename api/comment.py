# api/comment.py
from fastapi import APIRouter, HTTPException, Depends, status
from typing import List, Optional
from datetime import datetime
import uuid

from app.db.mongodb import get_database
from app.models.video import Comment
from app.schemas.comment import CommentCreate, CommentUpdate

router = APIRouter()


# 获取视频评论列表
@router.get("/videos/{video_id}/comments", response_model=List[Comment])
async def get_video_comments(
        video_id: str = Path(..., description="视频ID"),
        db=Depends(get_database),
        skip: int = 0,
        limit: int = 20
):
    # 检查视频是否存在
    video = await db.videos.find_one({"_id": video_id})
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    # 获取评论
    cursor = db.comments.find({"video_id": video_id}).sort("created_at", -1).skip(skip).limit(limit)
    comments = await cursor.to_list(limit)

    return comments


# 创建评论
@router.post("/videos/{video_id}/comments", response_model=Comment, status_code=status.HTTP_201_CREATED)
async def create_comment(
        video_id: str = Path(..., description="视频ID"),
        comment: CommentCreate = Depends(),
        db=Depends(get_database)
):
    # 检查视频是否存在
    video = await db.videos.find_one({"_id": video_id})
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    # 生成唯一ID
    comment_id = str(uuid.uuid4())

    # 转换为数据库格式
    comment_data = jsonable_encoder(comment)
    comment_data["_id"] = comment_id
    comment_data["video_id"] = video_id
    comment_data["created_at"] = datetime.now()
    comment_data["updated_at"] = datetime.now()

    # 插入数据库
    result = await db.comments.insert_one(comment_data)

    if result.inserted_id:
        # 更新视频评分
        await update_video_rating(video_id, db)
        return await db.comments.find_one({"_id": comment_id})

    raise HTTPException(status_code=500, detail="Failed to create comment")


# 更新评论
@router.put("/comments/{comment_id}", response_model=Comment)
async def update_comment(
        comment_id: str = Path(..., description="评论ID"),
        comment: CommentUpdate = Depends(),
        db=Depends(get_database)
):
    # 检查评论是否存在
    existing_comment = await db.comments.find_one({"_id": comment_id})
    if not existing_comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    # 更新数据
    comment_data = jsonable_encoder(comment)
    comment_data["updated_at"] = datetime.now()

    # 排除空值
    update_data = {k: v for k, v in comment_data.items() if v is not None}

    # 执行更新
    result = await db.comments.update_one(
        {"_id": comment_id},
        {"$set": update_data}
    )

    if result.modified_count:
        # 更新视频评分
        await update_video_rating(existing_comment["video_id"], db)
        return await db.comments.find_one({"_id": comment_id})

    return existing_comment


# 删除评论
@router.delete("/comments/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_comment(
        comment_id: str = Path(..., description="评论ID"),
        db=Depends(get_database)
):
    # 检查评论是否存在
    existing_comment = await db.comments.find_one({"_id": comment_id})
    if not existing_comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    # 删除评论
    await db.comments.delete_one({"_id": comment_id})

    # 更新视频评分
    await update_video_rating(existing_comment["video_id"], db)

    return None


# 辅助函数：更新视频评分
async def update_video_rating(video_id: str, db):
    # 获取所有评论
    cursor = db.comments.find({"video_id": video_id})
    comments = await cursor.to_list(None)

    if not comments:
        # 没有评论，评分设为0
        await db.videos.update_one(
            {"_id": video_id},
            {"$set": {"rating": 0.0}}
        )
        return

    # 计算平均评分
    total_rating = sum(comment["rating"] for comment in comments)
    avg_rating = total_rating / len(comments)

    # 更新视频评分
    await db.videos.update_one(
        {"_id": video_id},
        {"$set": {"rating": round(avg_rating, 1)}}
    )