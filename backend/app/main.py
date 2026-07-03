"""
AI Content Creation Agent — FastAPI entrypoint.

Phase 1 scope: app factory, CORS, health check.
Routers (auth, content, templates, admin, ...) are wired in later phases.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.APP_NAME,
        version="0.1.0",
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/health", tags=["System"])
    def health_check():
        return {"status": "ok", "app": settings.APP_NAME, "env": settings.APP_ENV}

    # Phase 2+: app.include_router(api_router, prefix=settings.API_V1_PREFIX)

    return app


app = create_app()
