from pydantic import BaseModel
from typing import List, Optional

class PharmaEvents(BaseModel):
    name: str
    date: str
    participants: List[str]
    location: Optional[str] = None
    description: Optional[str] = None
