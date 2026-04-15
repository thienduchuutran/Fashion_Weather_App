"""
APScheduler-based job scheduler. Runs inside the FastAPI process
for Phase 0. Extractable to a standalone worker in Phase 2.
"""
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

from config import get_settings

settings = get_settings()
scheduler = AsyncIOScheduler()


def setup_scheduler() -> None:
    """Register all background jobs. Call from FastAPI lifespan startup."""
    scheduler.add_job(
        dispatch_morning_notifications,
        CronTrigger(
            hour=settings.notification_send_hour_utc,
            minute=settings.notification_send_minute_utc,
        ),
        id="morning_notifications",
        replace_existing=True,
    )
    scheduler.add_job(
        refresh_trend_profile,
        CronTrigger(hour=0, minute=0),
        id="trend_refresh",
        replace_existing=True,
    )
    scheduler.start()


async def dispatch_morning_notifications() -> None:
    from workers.notification_dispatcher import run

    await run()


async def refresh_trend_profile() -> None:
    from workers.trend_ingestion import run

    await run()
