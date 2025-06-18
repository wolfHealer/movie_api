from typing import Optional
from beanie import Document
from datetime import datetime

class User(Document):
    phone_number: Optional[str] = None  # 用户手机号
    nickname: Optional[str] = None  # 昵称
    avatar: Optional[str] = None  # 头像
    add_date: Optional[datetime] = datetime.now()  # 创建时间
    edit_date: Optional[datetime] = datetime.now() # 编辑时间
    password: Optional[str] = None  # 密码

    class Settings:
        name = "user"