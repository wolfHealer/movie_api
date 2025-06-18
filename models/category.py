from datetime import datetime
from typing import Optional

from beanie import Document


class Category(Document):
    category_name: Optional[str] = None # 分类名称
    add_date: Optional[datetime] = datetime.now() # 创建时间
    edit_date: Optional[datetime] = None  # 编辑时间
    class Config:
        name="category"