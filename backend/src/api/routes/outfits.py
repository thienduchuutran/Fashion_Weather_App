from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from api.dependencies import get_outfit_repository
from api.schemas.outfit import OutfitResponse
from infrastructure.db.repositories.outfit_repository import OutfitRepository

router = APIRouter(prefix="/outfits", tags=["outfits"])


@router.get("/{outfit_id}", response_model=OutfitResponse)
async def get_outfit(
    outfit_id: UUID,
    repo: OutfitRepository = Depends(get_outfit_repository),
):
    outfit = await repo.get_by_id(outfit_id)
    if outfit is None:
        raise HTTPException(status_code=404, detail="Outfit not found")
    return outfit
