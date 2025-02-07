from typing import Optional
from beanie import Document
from datetime import datetime

class Cake(Document):
    add_date: datetime = datetime.now()
    edit_date: Optional[datetime] = None
    price: Optional[float] = None
    discount: Optional[float] = None
    image_url: Optional[str] = None
    name: Optional[str] = None
    type: Optional[int] = None  # type：1 蛋糕 2 面包 3 中式糕点
    manager_id: Optional[str] = None


    class Config:
        json_schema_extra = {
            "example": {
                "add_date": "2023-05-01 12:00:00",
                "edit_date": "2023-05-01 12:00:00",
                "price": 100,
                "discount": 0.9,
                "image_url": "https://www.baidu.com",
                "name": "蛋糕",
                "type": 1
            }
        }
    class Settings:
        name = "cake"

