from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: Optional[str] = None
    # 阿里云OSS配置
    OSS_ACCESS_KEY_ID = ""
    OSS_ACCESS_KEY_SECRET = ""
    OSS_ENDPOINT = ""

    class Config:
        env_file = ".env.dev"  # 指定环境变量文件为.env.dev 从该文件中加载配置项
        from_attributes = True  # 表示启用从类属性加载配置项的功能
