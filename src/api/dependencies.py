from typing import Annotated

from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.crud import VideoCRUDManager
from src.db.conn import AsyncSessionLocal


async def get_db_session() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session


async def get_crud_manager(
    session: Annotated[AsyncSession,
    Depends(get_db_session)]
) -> VideoCRUDManager:
    return VideoCRUDManager(session)
