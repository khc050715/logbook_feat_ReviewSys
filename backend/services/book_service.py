#Dépassement

import httpx
from lxml import etree
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("LIBRARY_API_KEY")
BASE_URL = "https://www.nl.go.kr/NL/search/openApi/search.do"

async def search_books(query: str):
    params = {
        "key": API_KEY,
        "kwd": query,
        "pageNum": 1,
        "pageSize": 10,
        "target": "bibliographic",
        "f": "xml"
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(BASE_URL, params=params)

    # XML 파싱 시작
    root = etree.fromstring(response.content)

    books = []
    for doc in root.findall(".//doc"):
        book = {
            "title": doc.findtext("title") or "",
            "author": doc.findtext("author") or "",
            "publisher": doc.findtext("publisher") or "",
            "isbn": doc.findtext("isbn") or "",
            "year": doc.findtext("year") or "",
        }
        books.append(book)

    return books