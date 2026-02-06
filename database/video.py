from bson import ObjectId

from models import Video
from typing import Optional



async def get_videos(page, limit,video_category,type,area,year,lang,sort):
    """
    获取视频列表
    """
    result = {
        "videos":[],
        "total": 0,
    }
    query = {}
    # 电视剧、电影、动漫、电影
    if video_category:
        query.update({"video_category":video_category})
    # type:类型
    if type:
        query.update({"type":type})
    # area: 地区
    if area:
        query.update({"area":area})
    # year:年份
    if year:
        query.update({"year":year})
    # lang:语言
    if lang:
        query.update({"lang":lang})

    pipeline = [
        {"$skip": (page - 1) * limit},
        {"$limit": limit},
        {"$project": {
            "id": {"$toString": "$_id"},
            "title": 1,
            "cover": 1,
            "score": 1,
            "type": 1,
            "year": 1,
            "area":1,
            "lang":1,
            "video_type":1,
            "add_date":1,
            "edit_date": 1,
            "view_count": 1,
            "like_count": 1,
            "dislike_count":1,
            "_id": 0
        }}
    ]
    if query:
        pipeline.insert(0,{"$match": query})
    # 排序
    if sort:
        pipeline.insert(1,{"$sort": {sort: -1}})
    videos = await Video.aggregate(pipeline).to_list()
    total = await Video.find(query).count()

    if videos:
        result["videos"] = videos
        result["total"] = total

    return result


async def get_video_info(video_id: Optional[str]):
    query = {}
    if video_id:
        query["_id"] = ObjectId(video_id)
    pipeline =[
        {"$project": {
            "title":1,
            "description":1,
            "video_url":1,
            "cover":1,
            "type": 1,
            "add_date": 1,
            "edit_date": 1,
            "view_count":1,
            "like_count":1,
            "dislike_count":1,
            "score":1,
            "actors":1,
            "director":1,
            "year":1,
            "lang":1,
            "area":1,
            "id":{"$toString":"$_id"},
            "_id":0,
            "duration":1,
            "desc":1,
            "genre":1,
            "episodes":1,
            "status":1,
            "episode_videos":1,
            "video_category":1
        }}
    ]
    if query:
        pipeline.insert(0,{"$match":query})
    video = await Video.aggregate(pipeline).to_list()
    if video:
        return video[0]
    return []


async def get_similar_videos(video_id: str, video_category: str = ""):
    """
    获取相似视频
    """
    limit = 1
    page = 10
    result = {
        "videos": [],
        "total": 0,
    }
    query = {}

    pipeline = [
        {"$sort": {"add_date": -1}
         },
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
    if query:
        pipeline.insert(0, {"$match": query})
    videos = await Video.aggregate(pipeline).to_list()
    total = await Video.find(query).count()

    if videos:
        result["videos"] = videos
        result["total"] = total

    return result


