from fastapi import APIRouter

from api.category import category_router as CategoryRouter
from api.comment import comment_router as CommentRouter
from api.video import video_router as VideoRouter

router = APIRouter()


router.include_router(CategoryRouter,tags=["目录"])
router.include_router(CommentRouter,tags=["评论"])
router.include_router(VideoRouter,tags=["视频"])


