from datetime import time
from uuid import UUID

from sqlalchemy import select

from infrastructure.db.models.user import User
from infrastructure.db.repositories.base_repository import BaseRepository


class UserRepository(BaseRepository):
    async def get_by_id(self, user_id: UUID) -> User | None:
        result = await self._session.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()

    async def get_by_device_id(self, device_id: str) -> User | None:
        result = await self._session.execute(
            select(User).where(User.device_id == device_id)
        )
        return result.scalar_one_or_none()

    async def upsert_by_device_id(
        self, device_id: str, timezone: str = "Asia/Seoul", style_region: str = "k-fashion"
    ) -> User:
        existing = await self.get_by_device_id(device_id)
        if existing is not None:
            return existing
        user = User(device_id=device_id, timezone=timezone, style_region=style_region)
        self._session.add(user)
        await self._session.commit()
        await self._session.refresh(user)
        return user

    async def update_preferences(
        self,
        user_id: UUID,
        notification_time: time | None = None,
        notification_enabled: bool | None = None,
        timezone: str | None = None,
        style_region: str | None = None,
    ) -> User | None:
        user = await self.get_by_id(user_id)
        if user is None:
            return None
        if notification_time is not None:
            user.notification_time = notification_time
        if notification_enabled is not None:
            user.notification_enabled = notification_enabled
        if timezone is not None:
            user.timezone = timezone
        if style_region is not None:
            user.style_region = style_region
        await self._session.commit()
        await self._session.refresh(user)
        return user

    async def list_with_notifications_enabled(self) -> list[User]:
        result = await self._session.execute(
            select(User).where(User.notification_enabled.is_(True))
        )
        return list(result.scalars().all())
