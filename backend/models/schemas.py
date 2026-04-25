# backend/models/schemas.py

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ── 유저 ──────────────────────────────────────────
class UserCreate(BaseModel):
    username: str
    email: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True


# ── 리뷰 생성 ─────────────────────────────────────
class ReviewCreate(BaseModel):
    user_id: int
    book_id: Optional[int] = None
    music_id: Optional[int] = None
    rating: float = Field(..., ge=1.0, le=5.0)   # 1.0 ~ 5.0
    content: Optional[str] = None

class ReviewUpdate(BaseModel):
    rating: Optional[float] = Field(None, ge=1.0, le=5.0)
    content: Optional[str] = None

class ReviewResponse(BaseModel):
    id: int
    user_id: int
    book_id: Optional[int]
    music_id: Optional[int]
    rating: float
    content: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True