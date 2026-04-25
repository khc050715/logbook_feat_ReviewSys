#Dépassement

from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from models.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    reviews = relationship("Review", back_populates="user")


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    author = Column(String(100))
    publisher = Column(String(100))
    isbn = Column(String(20), unique=True)
    year = Column(String(10))

    reviews = relationship("Review", back_populates="book")


class Music(Base):
    __tablename__ = "music"

    id = Column(Integer, primary_key=True, index=True)
    mb_id = Column(String(100), unique=True)  # MusicBrainz ID
    title = Column(String(200), nullable=False)
    artist = Column(String(100))
    album = Column(String(200))
    date = Column(String(20))

    reviews = relationship("Review", back_populates="music")


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=True)
    music_id = Column(Integer, ForeignKey("music.id"), nullable=True)
    rating = Column(Float, nullable=False)  # 1.0 ~ 5.0
    content = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="reviews")
    book = relationship("Book", back_populates="reviews")
    music = relationship("Music", back_populates="reviews")