# backend/services/review_service.py

from sqlalchemy.orm import Session
from models.models import Review, User, Book, Music
from models.schemas import ReviewCreate, ReviewUpdate
from fastapi import HTTPException


def get_db_review(db: Session, review_id: int):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(status_code=404, detail="리뷰를 찾을 수 없습니다.")
    return review


def create_review(db: Session, data: ReviewCreate):
    # book_id / music_id 둘 다 없거나 둘 다 있으면 에러
    if not data.book_id and not data.music_id:
        raise HTTPException(status_code=400, detail="book_id 또는 music_id 중 하나가 필요합니다.")
    if data.book_id and data.music_id:
        raise HTTPException(status_code=400, detail="book_id와 music_id를 동시에 지정할 수 없습니다.")

    # 유저 존재 확인
    if not db.query(User).filter(User.id == data.user_id).first():
        raise HTTPException(status_code=404, detail="유저를 찾을 수 없습니다.")

    # 아이템 존재 확인
    if data.book_id and not db.query(Book).filter(Book.id == data.book_id).first():
        raise HTTPException(status_code=404, detail="책을 찾을 수 없습니다.")
    if data.music_id and not db.query(Music).filter(Music.id == data.music_id).first():
        raise HTTPException(status_code=404, detail="음악을 찾을 수 없습니다.")

    review = Review(**data.model_dump())
    db.add(review)
    db.commit()
    db.refresh(review)
    return review


def get_reviews(db: Session, book_id: int = None, music_id: int = None, user_id: int = None):
    query = db.query(Review)
    if book_id:
        query = query.filter(Review.book_id == book_id)
    if music_id:
        query = query.filter(Review.music_id == music_id)
    if user_id:
        query = query.filter(Review.user_id == user_id)
    return query.order_by(Review.created_at.desc()).all()


def update_review(db: Session, review_id: int, data: ReviewUpdate):
    review = get_db_review(db, review_id)
    if data.rating is not None:
        review.rating = data.rating
    if data.content is not None:
        review.content = data.content
    db.commit()
    db.refresh(review)
    return review


def delete_review(db: Session, review_id: int):
    review = get_db_review(db, review_id)
    db.delete(review)
    db.commit()
    return {"message": f"리뷰 {review_id}번이 삭제되었습니다."}


def get_average_rating(db: Session, book_id: int = None, music_id: int = None):
    query = db.query(Review)
    if book_id:
        query = query.filter(Review.book_id == book_id)
    elif music_id:
        query = query.filter(Review.music_id == music_id)
    else:
        raise HTTPException(status_code=400, detail="book_id 또는 music_id가 필요합니다.")

    reviews = query.all()
    if not reviews:
        return {"average_rating": None, "count": 0}

    avg = sum(r.rating for r in reviews) / len(reviews)
    return {"average_rating": round(avg, 2), "count": len(reviews)}