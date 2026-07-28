import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from backend.rss.ingest import ingest_rss


if __name__ == "__main__":
    count = ingest_rss()
    print(f"Ingested {count} article chunks.")
