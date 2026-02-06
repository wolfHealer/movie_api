from fastapi import APIRouter

from routes.video import video_router as VideoRouter
from routes.user import user_router as UserRouter
from routes.comment import comment_router as CommentRouter

from routes.back_video import back_video_router as BackVideoRouter


# 用户端路由
front_router = APIRouter()


front_router.include_router(VideoRouter,tags=["客户端-视频"])
front_router.include_router(CommentRouter,tags=["客户端-评论"])
front_router.include_router(UserRouter,tags=["客户端-用户"])




# 管理员后台路由
back_router = APIRouter()
back_router.include_router(BackVideoRouter,tags=["管理后台-视频"])



