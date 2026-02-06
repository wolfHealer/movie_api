from pydantic_settings import BaseSettings
from typing import Optional
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
import models



class Settings(BaseSettings):
    # 数据库连接
    DATABASE_URL: Optional[str] = None
    
    # 开发环境 dev:开发环境 pro:生产环境 
    env_mode: str = "dev"

    # redis 配置
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0
    redis_password: str = ""

    secret_key:str = ""


    class Config:
        env_file = ".env.dev"
        from_attributes = True


# 全局settings引用
settings = Settings()
    

# 全局数据库客户端引用
_database_client: Optional[AsyncIOMotorClient] = None


async def initiate_database():
    """初始化数据库连接"""
    global _database_client
    if _database_client is None:
        _database_client = AsyncIOMotorClient(
            settings.DATABASE_URL,
            maxPoolSize=50, # 最大连接池大小
            minPoolSize=10, # 最小连接池大小
            maxIdleTimeMS=30000, # 最大空闲时间，单位毫秒
            waitQueueMultiple=20, # 等待队列倍数
            serverSelectionTimeoutMS=5000, # 服务器选择超时时间，单位毫秒
            connectTimeoutMS=10000,# 连接超时时间，单位毫秒
            socketTimeoutMS=None,# 套接字超时，单位毫秒
            retryWrites=True, # 启用写重试
            heartbeatFrequencyMS=10000,# 心跳频率，单位毫秒
            maxConnecting = 10, # 最大同时连接数
            )
    try:
        await init_beanie(
            database=_database_client.get_default_database(),
            document_models = models.__all__
        )
    except Exception as e:
        # 如果初始化失败，关闭客户端
        if _database_client:
            _database_client.close()
            _database_client = None
        print(f"数据库连接失败: {e}")



async def close_database():
    """关闭数据库连接"""
    global _database_client
    # 如果客户端存在，关闭连接
    if _database_client:
        try:
            _database_client.close()
        except Exception as e:
            print(f"关闭数据库连接失败: {e}")
        finally:
            _database_client = None
        

async def check_database_health():
    """检查数据库连接健康状态"""
    global _database_client
    if _database_client is None:
        return False
    try:
        # 使用ping命令检查连接
        await _database_client.admin.command("ping")
        return True
    except Exception as e:
        print(f"数据库健康检查失败: {e}")
        return False
        

async def get_database_client():
    """获取数据库客户端"""
    global _database_client

    if _database_client is None:
        await initiate_database()
    
    # 健康检查
    if not await check_database_health():
        print("数据库连接不健康，重新初始化")
        _database_client = None
        await initiate_database()
    
    return _database_client