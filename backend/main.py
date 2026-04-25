from fastapi import FastAPI
from routers.book_router import router as book_router
from routers.music_router import router as music_router
from routers.review_router import router as review_router
from models.database import engine
from models import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(book_router)
app.include_router(music_router)
app.include_router(review_router)

@app.get("/")
def read_root():
    return {"message": "서버 정상 작동 중"}