"""
Seed loader. Run once during dev setup:

    cd backend
    uv run python ../data/seed/load_seed.py

Idempotent: skips outfits whose `name` already exists.
"""
import asyncio
import json
import sys
from pathlib import Path

# Make backend/src importable when run from anywhere
BACKEND_SRC = Path(__file__).resolve().parents[2] / "backend" / "src"
if str(BACKEND_SRC) not in sys.path:
    sys.path.insert(0, str(BACKEND_SRC))

from sqlalchemy import select  # noqa: E402

from infrastructure.db.models.outfit import Outfit  # noqa: E402
from infrastructure.db.session import async_session_factory  # noqa: E402

SEED_FILE = Path(__file__).with_name("outfits.json")


async def main() -> None:
    data = json.loads(SEED_FILE.read_text(encoding="utf-8"))
    added = 0
    skipped = 0

    async with async_session_factory() as session:
        for entry in data:
            existing = await session.execute(
                select(Outfit).where(Outfit.name == entry["name"])
            )
            if existing.scalar_one_or_none() is not None:
                skipped += 1
                continue
            session.add(
                Outfit(
                    name=entry["name"],
                    description=entry.get("description", ""),
                    style_region=entry.get("style_region", "k-fashion"),
                    style_tags=entry.get("style_tags", []),
                    weather_tags=entry.get("weather_tags", []),
                    temp_min_c=entry.get("temp_min_c"),
                    temp_max_c=entry.get("temp_max_c"),
                    image_url=entry["image_url"],
                    source=entry.get("source", "manual"),
                    trend_score=entry.get("trend_score", 0.5),
                )
            )
            added += 1
        await session.commit()

    print(f"seed load: added={added} skipped={skipped}")


if __name__ == "__main__":
    asyncio.run(main())
