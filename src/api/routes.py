from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.params import Query
from starlette import status as http_status

from src.api import schemas
from src.api.crud import VideoCRUDManager
from src.api.dependencies import get_crud_manager
from src.db import models

crud_router = APIRouter()


@crud_router.post(
    path="/videos",
    response_model=schemas.VideoGet
)
async def create_video(
    payload: schemas.VideoCreate,
    manager: Annotated[VideoCRUDManager, Depends(get_crud_manager)]
):
    video = models.Video(**payload.model_dump())
    return await manager.create_one(video)


@crud_router.get(
    path="/videos",
    response_model=list[schemas.VideoGet]
)
async def list_videos(
    manager: Annotated[VideoCRUDManager, Depends(get_crud_manager)],
    status: Annotated[list[str] | None, Query()] = None,
    camera_number: Annotated[list[int] | None, Query()] = None,
    location: Annotated[list[str] | None, Query()] = None,
    start_time_from: Annotated[datetime | None, Query()] = None,
    start_time_to: Annotated[datetime | None, Query()] = None,
):
    return await manager.get_list(
        statuses=status,
        camera_numbers=camera_number,
        locations=location,
        start_time_from=start_time_from,
        start_time_to=start_time_to,
    )


@crud_router.get(
    path="/videos/{video_id}",
    response_model=schemas.VideoGet
)
async def get_video(
    video_id: int,
    manager: Annotated[VideoCRUDManager, Depends(get_crud_manager)]
):
    video = await manager.get_one(video_id)
    if not video:
        raise HTTPException(
            status_code=http_status.HTTP_404_NOT_FOUND,
            detail="Видео не найдено"
        )
    return video


@crud_router.patch(
    path="/videos/{video_id}/status",
    response_model=schemas.VideoGet
)
async def update_status(
    video_id: int,
    payload: schemas.VideoUpdateStatus,
    manager: Annotated[VideoCRUDManager, Depends(get_crud_manager)],
):
    video = await manager.update_status(video_id, status=payload.status)
    if not video:
        raise HTTPException(
            status_code=http_status.HTTP_404_NOT_FOUND,
            detail="Видео не найдено"
        )
    return video
