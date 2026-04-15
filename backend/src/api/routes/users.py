from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from api.dependencies import get_user_repository
from api.schemas.user import UserCreateRequest, UserPreferencesUpdateRequest, UserResponse
from infrastructure.db.repositories.user_repository import UserRepository

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserResponse, status_code=201)
async def create_user(
    body: UserCreateRequest,
    repo: UserRepository = Depends(get_user_repository),
):
    return await repo.upsert_by_device_id(
        device_id=body.device_id, timezone=body.timezone, style_region=body.style_region
    )


@router.patch("/{user_id}/preferences", response_model=UserResponse)
async def update_preferences(
    user_id: UUID,
    body: UserPreferencesUpdateRequest,
    repo: UserRepository = Depends(get_user_repository),
):
    updated = await repo.update_preferences(
        user_id=user_id,
        notification_time=body.notification_time,
        notification_enabled=body.notification_enabled,
        timezone=body.timezone,
        style_region=body.style_region,
    )
    if updated is None:
        raise HTTPException(status_code=404, detail="User not found")
    return updated
