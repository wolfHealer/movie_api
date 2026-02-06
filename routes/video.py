from fastapi import APIRouter, Query, Request
from database.video import get_videos, get_video_info
from services.video_service import get_recommendations_for_channel, get_recommendations_for_movie, \
    get_recommendations_for_anime, get_recommendations_for_shortplay, get_related_videos_by_id

video_router = APIRouter()



@video_router.get("/video",summary="视频列表",description="视频列表")
async def get_video_list(request: Request,
    type: str = Query(None, description="分类"),
    area: str = Query(None, description="地区"),
    year: int = Query(None, description="上映年份"),
    lang: str = Query(None, description="语言"),
    sort: str = Query("add_date", description="排序字段"),
    video_category: str = Query("channel", description="类型:channel、movie、anime、shortplay"),
    page: int = Query(1, gt=0, description="页码"),
    limit: int = Query(50, gt=0, lt=100, description="每页数量")):
    data = await get_videos(page,limit,video_category,type,area,year,lang,sort)
    result = {
        "code": 0,
        "message": "success",
        "data": data
    }
    return result




@video_router.get("/video/channel/recommendations", summary="获取电视剧推荐", description="获取电视剧推荐")
async def get_channel_recommendations(request: Request,
    page: int = Query(1, gt=0, description="页码"),
    limit: int = Query(50, gt=0, lt=100, description="每页数量")):
    """
    获取电视剧推荐
    """
    recommendations = await get_recommendations_for_channel(page,limit)
    result = {
        "code": 0,
        "message": "success",
        "data": recommendations
    }
    return result



@video_router.get("/video/movie/recommendations", summary="获取电影推荐", description="获取电影推荐")
async def get_movie_recommendations(request: Request,
        page: int = Query(1, gt=0, description="页码"),
        limit: int = Query(50, gt=0, lt=100, description="每页数量")):
    """
    获取电影推荐
    """
    recommendations = await get_recommendations_for_movie(page,limit)
    result = {
        "code": 0,
        "message": "success",
        "data": recommendations
    }
    return result



@video_router.get("/video/anime/recommendations", summary="获取动漫推荐", description="获取动漫推荐")
async def get_anime_recommendations(request: Request,
    page: int = Query(1, gt=0, description="页码"),
    limit: int = Query(50, gt=0, lt=100, description="每页数量")):
    """
    获取动漫推荐
    """
    recommendations = await get_recommendations_for_anime(page,limit)
    result = {
        "code": 0,
        "message": "success",
        "data": recommendations
    }
    return result



@video_router.get("/video/shortplay/recommendations", summary="获取短剧推荐", description="获取短剧推荐")
async def get_shortplay_recommendations(request: Request,
    page: int = Query(1, gt=0, description="页码"),
    limit: int = Query(50, gt=0, lt=100, description="每页数量")):
    """
    获取动漫推荐
    """
    recommendations = await get_recommendations_for_shortplay(page,limit)
    result = {
        "code": 0,
        "message": "success",
        "data": recommendations
    }
    return result



@video_router.get("/video/{video_id}", summary="获取视频信息", description="获取视频信息")
async def get_video_info_by_id(request: Request, video_id: str):
    """
    获取视频信息
    """
    video = await get_video_info(video_id)
    result = {
        "code": 0,
        "message": "success",
        "data": video
    }
    return result



@video_router.get("/video/{video_id}/related", summary="获取相关视频", description="根据当前视频ID获取相关视频推荐")
async def get_related_videos(
    request: Request,
    video_id: str,
    video_category: str = Query("", description="视频分类")
):
    """
    获取相关视频
    """
    print("video_id",video_id)
    print("video_category",video_category)
    # 调用相关视频推荐服务
    related_videos = await get_related_videos_by_id(video_id, video_category)
    result = {
        "code": 0,
        "message": "success",
        "data": related_videos
    }
    return result
