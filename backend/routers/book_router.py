#Dépassement

from fastapi import APIRouter
from services.book_service import search_books

router = APIRouter(prefix="/books", tags=["books"])

@router.get("/search")
async def search(query: str):
    results = await search_books(query)
    return {"results": results}