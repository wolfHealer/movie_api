from typing import Optional

from beanie import Document, PydanticObjectId
from pydantic import Field


class Wallet(Document):
    user_id: PydanticObjectId
    balance: Optional[float]= Field(title="佣金", description="佣金",default=0)



    class Settings:
        name = "wallet"
