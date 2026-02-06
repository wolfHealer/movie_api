"""
保证Redis连接的单例模式，避免重复连接。
"""
import asyncio
from typing import Dict
from redis.asyncio import aioredis
from config.config import Settings


settings = Settings()


async def create_redis_pool(db=2):
    """
    创建Redis连接池
    """
    redis = await aioredis.from_url(
        f"redis://:{settings.redis_host}:{settings.redis_port}",
        db=db,
        password=settings.redis_password,
        encoding="utf-8",
        decode_responses=True,# 解码响应为字符串
        max_connections=50,# 最大连接数
        retry_on_timeout=True,# 超时重试
        health_check_interval=30,# 健康检查间隔30s
        socket_keepalive=True,# 保持长连接
        socket_keepalive_options={}, # 保持长连接时间300s
    )


class RedisConnnection:
    """
    Redis连接类
    """
    _connections:Dict[int, aioredis.Redis] = {} # 存储Redis连接池
    _locks:Dict[int, asyncio.Lock] = {} # 存储Redis连接池的锁 ，每个db对应一个锁


    @classmethod
    async def get_redis_client(cls,db:int=2) -> aioredis.Redis:
        """获取Redis客户端，带健康检查和重连机制"""
        if db not in cls._locks:
            cls._locks[db] = asyncio.Lock()

        # 检查连接是否健康
        async with cls._locks[db]:
            if db not in cls._connections:
                try:
                    # 健康检查
                    await cls._connections[db].ping()
                    return cls._connections[db]
                except Exception as e:
                    # 连接不健康，关闭并重新创建
                    try:
                        await cls._connections[db].close()
                    except Exception:
                        pass
                    del cls._connections[db]
            # 创建新连接
            cls._connections[db] = await create_redis_pool(db)
            return cls._connections[db]
        
    
    @classmethod
    async def close_all_connections(cls):
        """关闭所有Redis连接"""
        for db,connection in cls._connections.items():
            try:
                await connection.close()
            except Exception:
                pass
        cls._connections.clear() # 清除所有连接
        cls._locks.clear() # 清除所有锁


async def get_redis_client(db:int=2) -> aioredis.Redis:
    """获取Redis客户端，带健康检查和重连机制"""
    return await RedisConnnection.get_redis_client(db)
