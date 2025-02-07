from typing import Optional

from beanie import Document


class Manager(Document):
    name: Optional[str] = None
    phone: Optional[str] = None
