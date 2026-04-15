from uuid import UUID

from sqlalchemy import select

from domain.entities.outfit import OutfitEntity
from infrastructure.db.models.outfit import Outfit
from infrastructure.db.repositories.base_repository import BaseRepository


def _to_entity(row: Outfit) -> OutfitEntity:
    return OutfitEntity(
        id=row.id,
        name=row.name,
        style_tags=list(row.style_tags or []),
        weather_tags=list(row.weather_tags or []),
        temp_min_c=row.temp_min_c,
        temp_max_c=row.temp_max_c,
        image_url=row.image_url,
        trend_score=row.trend_score,
        is_active=row.is_active,
        description=row.description or "",
    )


class OutfitRepository(BaseRepository):
    async def get_by_id(self, outfit_id: UUID) -> OutfitEntity | None:
        result = await self._session.execute(
            select(Outfit).where(Outfit.id == outfit_id)
        )
        row = result.scalar_one_or_none()
        return _to_entity(row) if row is not None else None

    async def list_active(self, style_region: str = "k-fashion") -> list[OutfitEntity]:
        result = await self._session.execute(
            select(Outfit).where(
                Outfit.is_active.is_(True), Outfit.style_region == style_region
            )
        )
        return [_to_entity(r) for r in result.scalars().all()]
