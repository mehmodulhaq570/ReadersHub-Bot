import hashlib

import feedparser
import httpx
from bs4 import BeautifulSoup

from backend.config import settings
from backend.rag.store import ArticleVectorStore


def clean_html(html: str) -> str:
    soup = BeautifulSoup(html or "", "html.parser")
    return " ".join(soup.get_text(" ").split())


def chunk_text(text: str, chunk_size: int = 900, overlap: int = 120) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks


def build_chunk_id(url: str, index: int) -> str:
    digest = hashlib.sha256(f"{url}:{index}".encode("utf-8")).hexdigest()
    return digest[:24]


def ingest_rss() -> int:
    if not settings.readershub_rss_url:
        raise ValueError("READERSHUB_RSS_URL is required")

    with httpx.Client(timeout=30, follow_redirects=True) as client:
        response = client.get(
            settings.readershub_rss_url,
            headers={"User-Agent": "ReadersHubAI/0.1"},
        )
        response.raise_for_status()

    feed = feedparser.parse(response.text)
    chunks = []

    for entry in feed.entries:
        title = entry.get("title", "Untitled")
        url = entry.get("link", "")
        raw_content = ""

        if entry.get("content"):
            raw_content = entry.content[0].value
        else:
            raw_content = entry.get("summary", "")

        text = clean_html(raw_content)
        for index, chunk in enumerate(chunk_text(text)):
            chunks.append(
                {
                    "id": build_chunk_id(url, index),
                    "title": title,
                    "url": url,
                    "text": chunk,
                }
            )

    ArticleVectorStore().add_chunks(chunks)
    return len(chunks)
