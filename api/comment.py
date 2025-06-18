# api/comment.py
from fastapi import APIRouter, HTTPException, Depends, status
from typing import List
from datetime import datetime
import uuid

from models import Video, Comment
from schemas.comment import CommentCreate, CommentUpdate
from services.video_comment import update_video_rating


comment_router = APIRouter()



@comment_router.get("/videos/{video_id}/comments",description="获取视频评论列表")
async def get_video_comments(
        video_id: str,
        skip: int = 0,
        limit: int = 20
):
    # 检查视频是否存在
    video = await Video.find_one({"_id": video_id})
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    # 获取评论
    comments = await Comment.find({"video_id": video_id}).sort("add_date:-1").skip(skip).limit(limit).to_list()

    return comments



@comment_router.post("/videos/{video_id}/comments",status_code=status.HTTP_201_CREATED,description="创建评论")
async def create_comment(video_id: str,comment: CommentCreate):
    # 检查视频是否存在
    video = await Video.find_one({"_id": video_id})
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    # 转换为数据库格式
    comment_data = await Comment(
        video_id=video_id,
        add_date=datetime.now()
    ).create()
    if comment_data:
        # 更新视频评分
        await update_video_rating(video_id)
        return await Comment.find_one({"_id":comment_data.id})

    raise HTTPException(status_code=500, detail="Failed to create comment")


#
@comment_router.put("/comments/{comment_id}",description="更新评论")
async def update_comment(comment_id: str,comment: CommentUpdate):
    # 检查评论是否存在
    existing_comment = await Comment.get(comment_id)
    if not existing_comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    # 更新数据
    comment_data = existing_comment.model_dump(exclude_unset=True)
    comment_data["edit_date"] = datetime.now()

    # 排除空值
    update_data = {k: v for k, v in comment_data.items() if v is not None}

    # 执行更新
    result = await Comment.update_one(
        {"_id": comment_id},
        {"$set": update_data}
    )

    if result.modified_count:
        # 更新视频评分
        await update_video_rating(existing_comment["video_id"])
        return await Comment.find_one({"_id": comment_id})

    return existing_comment


#
@comment_router.delete("/comments/{comment_id}", status_code=status.HTTP_204_NO_CONTENT,description="删除评论")
async def delete_comment(comment_id: str):
    # 检查评论是否存在
    existing_comment = await Comment.find_one({"_id": comment_id})
    if not existing_comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    # 删除评论
    await Comment.delete_one({"_id": comment_id})

    # 更新视频评分
    await update_video_rating(existing_comment["video_id"])

    return None
