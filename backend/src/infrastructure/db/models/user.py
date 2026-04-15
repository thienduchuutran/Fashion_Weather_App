from datetime import time

from sqlalchemy import Boolean, String, Time
from sqlalchemy.orm import Mapped, mapped_column

from infrastructure.db.base import Base


class User(Base):
    __tablename__ = "users"

    device_id: Mapped[str] = mapped_column(String(256), unique=True, nullable=False)
    timezone: Mapped[str] = mapped_column(String(64), nullable=False, default="Asia/Seoul")
    notification_time: Mapped[time] = mapped_column(Time, nullable=False, default=time(7, 30))
    notification_enabled: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    style_region: Mapped[str] = mapped_column(String(64), nullable=False, default="k-fashion")
    fcm_token: Mapped[str | None] = mapped_column(String(512), nullable=True)
