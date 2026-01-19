from datetime import datetime, timedelta

from pydantic import BaseModel, Field

from src.db.enums import VideoStatus


class VideoBase(BaseModel):
    video_path: str = Field(
        min_length=1,
        description="Путь к видеофайлу",
        examples=["/storage/camera1/2026-01-15_10-30-00.mp4"],
    )
    start_time: datetime = Field(
        description="Время начала записи",
        examples=["2026-01-15T10:30:00"],
    )
    duration: timedelta = Field(
        gt=timedelta(0),
        description="Длительность видео",
        examples=["PT1H"],
    )
    camera_number: int = Field(
        gt=0,
        description="Номер камеры",
        examples=[1, 2, 3],
    )
    location: str = Field(
        min_length=1,
        description="Локация камеры",
        examples=["Entrance"],
    )


class VideoGet(VideoBase):
    id: int
    status: VideoStatus
    created_at: datetime

    class Config:
        from_attributes = True


class VideoUpdateStatus(BaseModel):
    status: VideoStatus
