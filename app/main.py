from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.middlewares import RequestTimeMiddleware
from fastapi.middleware.cors import CORSMiddleware
from app.routers.auth import router as auth_router
from app.routers.resumes import router as resume_router
from app.routers.review import router as review_router
from app.routers.dashboard import router as dashboard_router
from app.core.config import settings
from app.core.redis import redis_client
from supabase import acreate_client

@asynccontextmanager
async def lifespan_handler(app : FastAPI):
    app.state.supabase = await acreate_client(
        settings.SUPABASE_URL,
        settings.SUPABASE_SECRET_KEY
    )
    try:
        yield
    finally:
        await redis_client.aclose()


app = FastAPI(lifespan=lifespan_handler, redoc_url=None, docs_url=None, openapi_url=None)
app.include_router(auth_router)
app.include_router(resume_router)
app.include_router(review_router)
app.include_router(dashboard_router)
app.add_middleware(RequestTimeMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def home():
    return {"message": "Welcome to ResumeLens API"}