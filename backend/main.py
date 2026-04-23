from fastapi import FastAPI
from routers.book_router import router as book_router
from routers.music_router import router as music_router

app = FastAPI()

app.include_router(book_router)
app.include_router(music_router)

@app.get("/")
def read_root():
    return {"message": "서버 정상 작동 중"}