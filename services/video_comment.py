# 辅助函数：更新视频评分
from models import Video, Comment


async def update_video_rating(video_id: str):
    # 获取所有评论
    comments= await Comment.find({"video_id": video_id}).to_list()

    if not comments:
        # 没有评论，评分设为0
        await Video.update_one(
            {"_id": video_id},
            {"$set": {"rating": 0.0}}
        )
        return

    # 计算平均评分
    total_rating = sum(comment["rating"] for comment in comments)
    avg_rating = total_rating / len(comments)

    # 更新视频评分
    await Video.update_one(
        {"_id": video_id},
        {"$set": {"rating": round(avg_rating, 1)}}
    )