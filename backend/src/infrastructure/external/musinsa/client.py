"""
Musinsa trend-source client (stub).

Phase 0: returns nothing. Phase 1: scrape top-100 weekly list.
Rate-limit politely and cache raw HTML to disk to avoid re-fetching.
"""
import logging

logger = logging.getLogger(__name__)


class MusinsaClient:
    async def fetch_top_100(self) -> list[dict]:
        # TODO(phase1): scrape or use their public JSON feed if available
        logger.info("musinsa.fetch_top_100 stub — returning empty list")
        return []
