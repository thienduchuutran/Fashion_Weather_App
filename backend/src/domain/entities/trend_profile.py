from dataclasses import dataclass, field
from datetime import date, datetime
from uuid import UUID


@dataclass
class TrendProfileEntity:
    id: UUID
    style_region: str
    window_start: date
    window_end: date
    top_style_tags: list[str]
    top_outfit_ids: list[UUID]
    computed_at: datetime
    raw_signals: dict = field(default_factory=dict)
