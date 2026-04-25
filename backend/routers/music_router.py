#Dépassement

from fastapi import APIRouter
from services.music_service import search_music

router = APIRouter(prefix="/music", tags=["music"])

@router.get("/search")
async def search(query: str):
    results = await search_music(query)
    return {"results": results}