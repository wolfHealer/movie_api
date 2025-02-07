from typing import Optional

import pymongo
from beanie import Document, Indexed, Link
from pydantic import Field
from datetime import datetime

class User(Document):
    phone_number: Indexed(str,pymongo.TEXT) = Field(title="用户手机号",description="手机号码",min_length=11,default=None)
    name: Optional[str] = Field(title="姓名", description="姓名", default=None)
    nickname: Optional[str] = Field(title="昵称", description="昵称", default=None)
    avatar: Optional[str]=Field(title="头像",description="头像",default=None)
    add_date: Optional[datetime] = datetime.now()
    edit_date: Optional[datetime] = datetime.now()
    # wallet:Link[Wallet]=Field(title="钱包",description="钱包",default=None)