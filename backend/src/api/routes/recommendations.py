from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query

from api.dependencies import get_recommendation_service
from api.schemas.recommendation import DailyRecommendationResponse, FeedbackRequest
from application.services.recommendation_service import RecommendationService

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


@router.get("/daily", response_model=DailyRecommendationResponse)
async def get_daily_recommendation(
    latitude: float = Query(..., ge=-90, le=90),
    longitude: float = Query(..., ge=-180, le=180),
    user_id: UUID = Query(...),
    service: RecommendationService = Depends(get_recommendation_service),
):
    result = await service.get_or_create_daily(
        user_id=user_id, latitude=latitude, longitude=longitude
    )
    if result is None:
        raise HTTPException(status_code=404, detail="No outfit available for this weather")
    return result


@router.post("/{recommendation_id}/feedback", status_code=204)
async def submit_feedback(
    recommendation_id: UUID,
    body: FeedbackRequest,
    service: RecommendationService = Depends(get_recommendation_service),
):
    await service.submit_feedback(
        recommendation_id=recommendation_id, feedback_type=body.feedback_type
    )
    return None
