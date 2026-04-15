"""
Batch-precompute FashionCLIP embeddings for every active outfit.

Phase 1 entry point. In Phase 0 this file is a stub; running it
raises SystemExit because ml_enabled=False.

Intended usage:
    uv run python ml/scripts/precompute_embeddings.py
"""
import asyncio
import sys
from pathlib import Path

BACKEND_SRC = Path(__file__).resolve().parents[2] / "backend" / "src"
if str(BACKEND_SRC) not in sys.path:
    sys.path.insert(0, str(BACKEND_SRC))

from config import get_settings  # noqa: E402
from infrastructure.ml.fashion_clip import get_fashion_clip  # noqa: E402


async def main() -> None:
    settings = get_settings()
    if not settings.ml_enabled:
        raise SystemExit("ml_enabled=False — enable it in .env before running")

    clip = get_fashion_clip()
    # TODO(phase1): load all outfits with NULL embedding, embed_image_url(url),
    #               UPDATE outfits SET embedding = :vec WHERE id = :id
    _ = clip
    print("precompute_embeddings: placeholder — implement in Phase 1")


if __name__ == "__main__":
    asyncio.run(main())
