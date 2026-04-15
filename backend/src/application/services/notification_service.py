"""
NotificationService — sends push notifications and logs every attempt.
Phase 0: thin pass-through to FCMClient.
"""
import logging
from uuid import UUID

from infrastructure.notifications.fcm import FCMClient

logger = logging.getLogger(__name__)


class NotificationService:
    def __init__(self, fcm: FCMClient) -> None:
        self._fcm = fcm

    async def send_recommendation_push(
        self,
        user_id: UUID,
        fcm_token: str,
        outfit_id: UUID,
        title: str,
        body: str,
    ) -> bool:
        return await self._fcm.send(
            token=fcm_token,
            title=title,
            body=body,
            data={"outfit_id": str(outfit_id), "user_id": str(user_id)},
        )
