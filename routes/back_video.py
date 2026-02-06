from fastapi import APIRouter,Request,Query
from database.video import get_videos
from schemas.video import VideoCreate, VideoUpdate

back_video_router = APIRouter()



@back_video_router.get("/video",summary="获取视频列表",description="获取视频列表")
async def get_video_list(request: Request,
    page: int = Query(1, gt=0, description="页码"),
    limit: int = Query(50, gt=0, lt=100, description="每页数量")):
    result = await get_videos(page, limit)
    return result


@back_video_router.post("/video/upload",summary="上传视频",description="上传视频")
async def update_video(request: Request):
    """
    上传单个视频
    """
    pass


@back_video_router.post("/video",summary="新建视频",description="新建视频")
async def create_video(request:Request, video_create: VideoCreate):
    pass


@back_video_router.put("/video",summary="更新视频",description="更新视频")
async def update_video(request:Request, video_update: VideoUpdate):
    pass



@back_video_router.post("/video/toggle",summary="上下架",description="上下架")
async def toggle_video(request:Request,video_id:str):
    pass


@back_video_router.delete("/video",summary="删除视频",description="删除视频")
async def delete_video(request:Request,video_id:str):
    pass