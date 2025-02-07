import datetime

from beanie import Document
from pydantic import Field

# 角色管理
class Role(Document):
    role_name: str = Field(..., description="角色名称")
    permission_name: str = Field(..., description="权限名称")
    add_date: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    edit_date:datetime = Field(default_factory=datetime.utcnow, description="修改时间")
    remark: str =Field(..., description="备注")


# 用户管理
class Admin(Document):
    fullname: str
    password: str
    phone: str = Field(..., description="手机号")
    status: int = Field(default=1, description="状态")  # status:1 正常 0:禁用
    role_id: list = Field(..., description="角色id")
    remark: str = Field(..., description="备注")
    add_date: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    edit_date:datetime = Field()
    role_info:list