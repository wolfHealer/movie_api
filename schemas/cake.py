from typing import Optional

from pydantic import BaseModel

class CakeInfo(BaseModel):
    id: Optional[str]=None
    name: Optional[str]=None
    price: Optional[float]=None
    discount: Optional[float]=None
    type: Optional[int]=None
    image_url: Optional[str]=None
