#Dépassement

import httpx
from lxml import etree
from urllib.parse import quote

BASE_URL = "https://musicbrainz.org/ws/2/recording"
HEADERS = {"User-Agent": "music-book-app/1.0 (learning project)"}

async def search_music(query: str):
    params = {
        "query": quote(query),
        "limit": 10,
        "fmt": "xml"
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(BASE_URL, params=params, headers=HEADERS)

    root = etree.fromstring(response.content)

    ns = {"mb": "http://musicbrainz.org/ns/mmd-2.0#"}

    tracks = []
    for recording in root.findall(".//mb:recording", ns):
        artist_el = recording.find(".//mb:artist-credit/mb:name-credit/mb:artist/mb:name", ns)
        artist = artist_el.text if artist_el is not None else ""

        release_el = recording.find(".//mb:release-list/mb:release/mb:title", ns)
        album = release_el.text if release_el is not None else ""

        date_el = recording.find(".//mb:release-list/mb:release/mb:date", ns)
        date = date_el.text if date_el is not None else ""

        track = {
            "id": recording.get("id"),
            "title": recording.findtext("mb:title", namespaces=ns) or "",
            "artist": artist,
            "album": album,
            "date": date,
        }
        tracks.append(track)

    return tracks