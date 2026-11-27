"""
SaigonBite — Online Food Delivery Hub Platform (OFDH)
FastAPI Application Entrypoint (Team A1 — Author: Le Trung Hung, 522H0032).

Wires:
- UC1: /api/uc1/* and /api/catalog/*
- UC2: /api/uc2/*
- UC3: /api/uc3/*
- UC4: /api/uc4/*
- System endpoints: /api/health, /api/demo/reset
- Interactive Web UI (src/view/) mounted at /
- Swagger UI at /docs
"""

from __future__ import annotations

import sqlite3
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from src.api.uc1_routes import catalog_router, router as uc1_router
from src.api.uc2_routes import router as uc2_router
from src.api.uc3_routes import router as uc3_router
from src.api.uc4_routes import router as uc4_router
from src.dao.db import DatabaseManager, default_db

VIEW_DIR = Path(__file__).resolve().parent / "view"


def create_app(db: Optional[DatabaseManager] = None) -> FastAPI:
    """Application factory supporting isolated DB injection for automated tests."""
    active_db = db or default_db

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.db.ensure_initialized()
        yield

    application = FastAPI(
        title="SaigonBite OFDH — Team A1",
        description=(
            "Online Food Delivery Hub Platform (OFDH) — Integrated 4-Use-Case Subsystem "
            "(UC1 Place Order, UC2 Manage Hubs & Capacity, UC3 Kitchen Order Decision, "
            "UC4 Management Reports). Author: Le Trung Hung (522H0032)."
        ),
        version="1.0.0",
        lifespan=lifespan,
    )
    application.state.db = active_db

    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @application.exception_handler(sqlite3.Error)
    async def sqlite_exception_handler(
        request: Request, exc: sqlite3.Error
    ) -> JSONResponse:
        return JSONResponse(
            status_code=500,
            content={
                "detail": {
                    "error_code": "DATABASE_ERROR",
                    "message": "A database constraint or transaction error occurred.",
                }
            },
        )

    # Mount UC1–UC4 & Catalogue API routers
    application.include_router(catalog_router)
    application.include_router(uc1_router)
    application.include_router(uc2_router)
    application.include_router(uc3_router)
    application.include_router(uc4_router)

    @application.get("/api/health", tags=["System"])
    def health_check(request: Request) -> dict:
        db_mgr: DatabaseManager = getattr(request.app.state, "db", default_db)
        return {
            "status": "ok",
            "team": "Team A1",
            "author": "Le Trung Hung (522H0032)",
            "db_path": str(db_mgr.db_path),
            "use_cases": ["UC1", "UC2", "UC3", "UC4"],
        }

    @application.post("/api/demo/reset", tags=["System"])
    def reset_demo_database(request: Request) -> dict:
        db_mgr: DatabaseManager = getattr(request.app.state, "db", default_db)
        db_mgr.reset_demo_db()
        request.app.state.uc4_controller = None
        return {
            "status": "reset_complete",
            "message": "SaigonBite OFDH demo database reset to clean HCMC seed dataset.",
            "db_path": str(db_mgr.db_path),
        }

    # Serve Web UI static assets (styles.css, app.js) and SPA root (index.html)
    if VIEW_DIR.exists():
        application.mount("/static", StaticFiles(directory=str(VIEW_DIR)), name="static")

    @application.get("/", include_in_schema=False)
    def serve_index() -> FileResponse:
        return FileResponse(str(VIEW_DIR / "index.html"))

    @application.get("/styles.css", include_in_schema=False)
    def serve_styles() -> FileResponse:
        return FileResponse(str(VIEW_DIR / "styles.css"), media_type="text/css")

    @application.get("/app.js", include_in_schema=False)
    def serve_app_js() -> FileResponse:
        return FileResponse(str(VIEW_DIR / "app.js"), media_type="application/javascript")

    return application


app = create_app()
