# backend/routers/review_router.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional

from models.database import SessionLocal
from models.schemas import ReviewCreate, ReviewUpdate, ReviewResponse
from services import review_service

router = APIRouter(prefix="/reviews", tags=["reviews"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=ReviewResponse, summary="리뷰 작성")
def create_review(data: ReviewCreate, db: Session = Depends(get_db)):
    return review_service.create_review(db, data)


@router.get("/", response_model=list[ReviewResponse], summary="리뷰 목록 조회")
def get_reviews(
    book_id: Optional[int] = None,
    music_id: Optional[int] = None,
    user_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    return review_service.get_reviews(db, book_id, music_id, user_id)


@router.get("/rating", summary="평균 레이팅 조회")
def get_rating(
    book_id: Optional[int] = None,
    music_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    return review_service.get_average_rating(db, book_id, music_id)


@router.get("/{review_id}", response_model=ReviewResponse, summary="리뷰 단건 조회")
def get_review(review_id: int, db: Session = Depends(get_db)):
    return review_service.get_db_review(db, review_id)


@router.put("/{review_id}", response_model=ReviewResponse, summary="리뷰 수정")
def update_review(review_id: int, data: ReviewUpdate, db: Session = Depends(get_db)):
    return review_service.update_review(db, review_id, data)


@router.delete("/{review_id}", summary="리뷰 삭제")
def delete_review(review_id: int, db: Session = Depends(get_db)):
    return review_service.delete_review(db, review_id)