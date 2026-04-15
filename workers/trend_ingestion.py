"""
Trend ingestion worker (Phase 0 stub).

Phase 0: writes a placeholder trend_profile row for the current day
so downstream code always has something to read.
Phase 1: fetch Musinsa top-100, compute rolling window, update outfits.trend_score.
"""
import logging
from datetime import date, datetime, timezone

from infrastructure.db.models.notification import IngestionRun
from infrastructure.db.models.trend import TrendProfile
from infrastructure.db.session import async_session_factory

logger = logging.getLogger(__name__)


async def run() -> None:
    async with async_session_factory() as session:
        run_row = IngestionRun(
            source="manual",
            status="running",
            started_at=datetime.now(timezone.utc),
        )
        session.add(run_row)
        await session.commit()

        try:
            today = date.today()
            profile = TrendProfile(
                style_region="k-fashion",
                window_start=today,
                window_end=today,
                top_style_tags=[],
                top_outfit_ids=[],
                raw_signals={},
                computed_at=datetime.now(timezone.utc),
            )
            session.add(profile)

            run_row.status = "completed"
            run_row.completed_at = datetime.now(timezone.utc)
            run_row.items_added = 1
            await session.commit()
            logger.info("trend_ingestion.run completed (stub)")
        except Exception as exc:  # noqa: BLE001
            run_row.status = "failed"
            run_row.error_message = str(exc)
            run_row.completed_at = datetime.now(timezone.utc)
            await session.commit()
            logger.exception("trend_ingestion.run failed")
            raise
