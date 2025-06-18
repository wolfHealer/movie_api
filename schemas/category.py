from typing import Optional

from pydantic import BaseModel


class CategoryCreate(BaseModel):
    category_name: Optional[str] = None


class UpdateCategory(BaseModel):
    category_name: Optional[str] = None
