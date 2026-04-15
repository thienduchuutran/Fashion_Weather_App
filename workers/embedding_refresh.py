"""
Embedding refresh worker (Phase 0 stub).

Phase 1: iterate outfits with NULL embedding, call FashionCLIP,
write 512-dim vector to outfits.embedding. Runs nightly.
"""
import logging

logger = logging.getLogger(__name__)


async def run() -> None:
    # TODO(phase1): batch-embed outfits missing embedding, upsert into outfits.embedding
    logger.info("embedding_refresh.run stub — no-op in phase 0")
