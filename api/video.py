from fastapi import APIRouter, UploadFile

from models import Video
import logging
from PIL import Image
from core.config import Settings


video_router = APIRouter()
# 配置日志
logging.basicConfig(level=logging.INFO,format='%(asctime)s - %(levelname)s - %(message)s')






@video_router.get("/get_video_list",description="获取视频列表")
async def get_video_list(skip:int =0,limit:int=10):
    videos = Video.find().skip(skip).limit(limit).to_list()
    return videos
# 2.获取单个视频详情

@video_router.get('/get_video_detail',description="获取单个视频详情")
async def get_video_detail():
    pass
@video_router.post('/upload_video',description="上传视频")
async def upload_video(title: str,category: str,description: str,file_list:list[UploadFile]):
    try:
        if not file_list:
            return {"message":"没有上传任何文件!"}

    except Exception as e:
        print("e")


