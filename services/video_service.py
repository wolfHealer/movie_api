from models import Video
from database.video import get_similar_videos


async def get_recommendations_for_channel(page,limit):
    """
    获取电视剧推荐
    """
    result = {
        "videos": [],
        "total": 0,
    }
    query = {"video_category": "channel"}
    pipeline = [
        {"$match": query},
        {"$sort": {"add_date": -1}
         },
        {"$skip": (page - 1) * limit},
        {"$limit": limit},
        {"$project": {
            "id": {"$toString": "$_id"},
            "title": 1,
            "cover": 1,
            "score": 1,
            "type": 1,
            "year": 1,
            "area": 1,
            "lang": 1,
            "video_type": 1,
            "add_date": 1,
            "edit_date": 1,
            "view_count": 1,
            "like_count": 1,
            "dislike_count": 1,
            "_id": 0
        }}
    ]
    videos = await Video.aggregate(pipeline).to_list()
    total = await Video.find(query).count()

    if videos:
        result["videos"] = videos
        result["total"] = total

    return result




async def get_recommendations_for_movie(page,limit):
    """
    获取电影推荐
    """
    result = {
        "videos": [],
        "total": 0,
    }
    query = {"video_category": "movie"}
    pipeline = [
        {"$match": query},
        {"$sort": {"add_date": -1}
         },
        {"$skip": (page - 1) * limit},
        {"$limit": limit},
        {"$project": {
            "id": {"$toString": "$_id"},
            "title": 1,
            "cover": 1,
            "score": 1,
            "type": 1,
            "year": 1,
            "area": 1,
            "lang": 1,
            "video_type": 1,
            "add_date": 1,
            "edit_date": 1,
            "view_count": 1,
            "like_count": 1,
            "dislike_count": 1,
            "_id": 0
        }}
    ]
    videos = await Video.aggregate(pipeline).to_list()
    total = await Video.find(query).count()

    if videos:
        result["videos"] = videos
        result["total"] = total

    return result



async def get_recommendations_for_anime(page,limit):
    """
    获取动漫推荐
    """
    result = {
        "videos": [],
        "total": 0,
    }
    query = {"video_category": "anime"}
    pipeline = [
        {"$match": query},
        {"$sort": {"add_date": -1}
         },
        {"$skip": (page - 1) * limit},
        {"$limit": limit},
        {"$project": {
            "id": {"$toString": "$_id"},
            "title": 1,
            "cover": 1,
            "score": 1,
            "type": 1,
            "year": 1,
            "area": 1,
            "lang": 1,
            "video_type": 1,
            "add_date": 1,
            "edit_date": 1,
            "view_count": 1,
            "like_count": 1,
            "dislike_count": 1,
            "_id": 0
        }}
    ]
    videos = await Video.aggregate(pipeline).to_list()
    total = await Video.find(query).count()

    if videos:
        result["videos"] = videos
        result["total"] = total

    return result



async def get_recommendations_for_shortplay(page,limit):
    """
    获取动漫推荐
    """
    result = {
        "videos": [],
        "total": 0,
    }
    query = {"video_category": "shortplay"}
    pipeline = [
        {"$match": query},
        {"$sort": {"add_date": -1}
         },
        {"$skip": (page - 1) * limit},
        {"$limit": limit},
        {"$project": {
            "id": {"$toString": "$_id"},
            "title": 1,
            "cover": 1,
            "score": 1,
            "type": 1,
            "year": 1,
            "area": 1,
            "lang": 1,
            "video_type": 1,
            "add_date": 1,
            "edit_date": 1,
            "view_count": 1,
            "like_count": 1,
            "dislike_count": 1,
            "_id": 0
        }}
    ]
    videos = await Video.aggregate(pipeline).to_list()
    total = await Video.find(query).count()

    if videos:
        result["videos"] = videos
        result["total"] = total

    return result


async def get_related_videos_by_id(video_id: str, video_category: str = ""):
    """
    根据当前视频ID获取相关视频
    """

    # 查询相似视频
    related_videos = await get_similar_videos(video_id, video_category)
    return related_videos
