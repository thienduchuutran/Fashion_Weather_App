from datetime import time
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class UserCreateRequest(BaseModel):
    device_id: str = Field(min_length=1, max_length=256)
    timezone: str = "Asia/Seoul"
    style_region: str = "k-fashion"


class UserPreferencesUpdateRequest(BaseModel):
    notification_time: time | None = None
    notification_enabled: bool | None = None
    timezone: str | None = None
    style_region: str | None = None


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    device_id: str
    timezone: str
    notification_time: time
    notification_enabled: bool
    style_region: str
