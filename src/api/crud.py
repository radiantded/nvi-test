from datetime import datetime

from sqlalchemy import select, update, Sequence
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.enums import VideoStatus
from src.db.models import Video


class VideoCRUDManager:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_one(self, video: Video) -> Video:
        self.session.add(video)
        await self.session.commit()
        await self.session.refresh(video)
        return video

    async def get_one(self, video_id: int) -> Video | None:
        return await self.session.get(Video, video_id)

    async def get_list(
        self,
        statuses: list[str] | None = None,
        camera_numbers: list[int] | None = None,
        locations: list[str] | None = None,
        start_time_from: datetime | None = None,
        start_time_to: datetime | None = None,
    ) -> Sequence[Video]:
        filters = []

        if statuses:
            filters.append(Video.status.in_(statuses))
        if camera_numbers:
            filters.append(Video.camera_number.in_(camera_numbers))
        if locations:
            filters.append(Video.location.in_(locations))
        if start_time_from:
            filters.append(Video.start_time >= start_time_from)
        if start_time_to:
            filters.append(Video.start_time <= start_time_to)

        stmt = select(Video).where(*filters)
        return (await self.session.scalars(stmt)).all()

    async def update_status(
        self,
        video_id:
        int,
        status: VideoStatus
    ) -> Video | None:
        stmt = update(Video).where(
            Video.id == video_id
        ).values(status=status).returning(Video)
        result = await self.session.scalars(stmt)
        await self.session.commit()
        return result.one()
