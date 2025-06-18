from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
import models
from core.config import Settings
from oss2 import Auth,Bucket


# 初始化数据库
async def initialize_database():
    client = AsyncIOMotorClient(Settings().DATABASE_URL)  # 创建一个异步MongoDB客户端
    await init_beanie(
    database=client.get_default_database(),document_models=models.__all__)  # init_beanie 初始化Beanie ORM,传入默认数据库和所有文档模型
