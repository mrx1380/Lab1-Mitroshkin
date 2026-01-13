from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class NewsBase(BaseModel):
    title: str = Field(..., min_length=5)
    content: str = Field(..., min_length=10)
    category: str = Field(..., min_length=3)

class NewsCreate(NewsBase):
    pass

class NewsUpdate(BaseModel):
    title: Optional[str]
    content: Optional[str]
    category: Optional[str]

class NewsResponse(NewsBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
