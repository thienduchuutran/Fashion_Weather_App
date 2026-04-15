"""
TrendService — reads the latest trend profile for a style region.

Phase 0: no real ingestion. Returns a stub profile with an empty
tag list and no outfit ids — the ranker falls back to per-outfit
trend_score in that case.
"""
from datetime import date, datetime, timezone
from uuid import uuid4

from domain.entities.trend_profile import TrendProfileEntity


class TrendService:
    async def get_latest(self, style_region: str = "k-fashion") -> TrendProfileEntity:
        # TODO(phase1): query trend_profiles by style_region, ORDER BY window_end DESC
        today = date.today()
        return TrendProfileEntity(
            id=uuid4(),
            style_region=style_region,
            window_start=today,
            window_end=today,
            top_style_tags=[],
            top_outfit_ids=[],
            computed_at=datetime.now(timezone.utc),
            raw_signals={},
        )
