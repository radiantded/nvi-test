from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.api.routes import crud_router
from src.config import ALLOWED_ORIGIN

app = FastAPI(
    title="Video Service API",
    description=(
        "REST API сервис для управления метаданными видео.\n\n"
        "Позволяет:\n"
        "- добавлять видео\n"
        "- получать список с фильтрацией\n"
        "- получать видео по ID\n"
        "- обновлять статус видео"
    ),
    version="1.0.1"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(crud_router)

