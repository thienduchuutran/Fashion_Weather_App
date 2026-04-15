"""
Firebase Cloud Messaging client (legacy HTTP API for simplicity).

Phase 0: if FCM_SERVER_KEY is empty, `send()` is a no-op that
returns False and logs the intent. This lets the rest of the flow
be exercised end-to-end without real credentials.
"""
import logging

import httpx

from config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()

FCM_ENDPOINT = "https://fcm.googleapis.com/fcm/send"


class FCMClient:
    async def send(
        self, token: str, title: str, body: str, data: dict | None = None
    ) -> bool:
        if not settings.fcm_server_key:
            logger.info("fcm.send skipped (no FCM_SERVER_KEY): title=%r", title)
            return False

        payload = {
            "to": token,
            "notification": {"title": title, "body": body},
            "data": data or {},
            "priority": "high",
        }
        headers = {
            "Authorization": f"key={settings.fcm_server_key}",
            "Content-Type": "application/json",
        }
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                resp = await client.post(FCM_ENDPOINT, json=payload, headers=headers)
                resp.raise_for_status()
            return True
        except httpx.HTTPError as exc:
            logger.error("fcm.send failed: %s", exc)
            return False
