from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.api.routes import crud_router
from src.config import ALLOWED_ORIGIN

app = FastAPI(title="Video Service API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(crud_router)

