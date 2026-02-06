from datetime import datetime
from typing import Optional
from beanie import Document


class User(Document):
    username: str  # 用户名 必传+唯一
    password: str             # 密码 必传
    email: Optional[str] = None       # 邮箱 可选
    add_date: Optional[datetime] = datetime.now()  # 修复：原写法少了赋值，规范写法
    edit_date: Optional[datetime] = None         # 修改时间
    phone: Optional[str] = None       # 手机号 可选

    is_vip: Optional[bool] = False             # 是否是VIP用户，默认：非VIP
    vip_type: Optional[str] = "normal"  # VIP类型，默认：普通会员 | 可选：svip(超级会员)
    vip_expire: Optional[datetime] = None  # VIP到期时间 | None=永久VIP/非VIP

    # ========== 你原有的Settings，修复1个小bug ==========
    class Settings:
        name = "user"  # 原代码后面多了个逗号 → name=("user",) 是元组，这里改成字符串，不影响运行但规范

    @property
    def is_valid_vip(self) -> bool:
        """
        核心属性：判断是否是【有效VIP用户】
        返回True的条件：是VIP + (永久VIP 或 到期时间大于当前时间)
        业务层直接用：user.is_valid_vip 即可，不用手写判断逻辑
        """
        if not self.is_vip:
            return False
        # vip_expire=None → 永久VIP
        if self.vip_expire is None:
            return True
        # 到期时间大于当前时间 → 有效VIP
        return self.vip_expire >= datetime.now()