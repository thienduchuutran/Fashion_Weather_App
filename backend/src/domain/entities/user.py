from dataclasses import dataclass
from datetime import time
from uuid import UUID


@dataclass
class UserEntity:
    id: UUID
    device_id: str
    timezone: str = "Asia/Seoul"
    notification_time: time = time(7, 30)
    notification_enabled: bool = True
    style_region: str = "k-fashion"
