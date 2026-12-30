
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.auth import router as auth_router
from app.api.profile import router as profile_router
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "A local-first AI learning and career growth platform."
    )
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register API routers.
app.include_router(
    auth_router,
    prefix=settings.api_prefix
)

app.include_router(
    profile_router,
    prefix=settings.api_prefix
)


@app.get("/", tags=["Root"])
def root():
    return {
        "application": settings.app_name,
        "version": settings.app_version,
        "message": "AI Career & SkillForge API is running."
    }


@app.get(f"{settings.api_prefix}/health", tags=["Health"])
def health_check():
    return {
        "status": "ok",
        "application": settings.app_name,
        "version": settings.app_version
    }
