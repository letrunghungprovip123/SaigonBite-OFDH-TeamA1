"""
UC4 FastAPI Router (Produce Management Reports) for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Endpoints (per docs/CONTRACTS.md):
- GET  /api/uc4/filters
- POST /api/uc4/reports
- GET  /api/uc4/reports/{report_id}/export?format=CSV|PDF
- GET  /api/uc4/audit-logs
"""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import Response

from src.controller.report_controller import ReportController
from src.dao.db import DatabaseManager, default_db
from src.domain.exceptions import NotFoundError
from src.dto.schemas import (
    ManagementReportDTO,
    ReportAuditLogDTO,
    ReportCriteriaDTO,
    ReportFilterInitDTO,
)

router = APIRouter(prefix="/api/uc4", tags=["UC4 - Produce Management Reports"])


def _get_controller(request: Request) -> ReportController:
    """Resolve ReportController bound to app.state.db (or default_db fallback)."""
    db: DatabaseManager = getattr(request.app.state, "db", None) or default_db
    cached: ReportController | None = getattr(request.app.state, "uc4_controller", None)
    if cached is not None and cached.db is db:
        return cached
    controller = ReportController(db=db)
    request.app.state.uc4_controller = controller
    return controller


@router.get("/filters", response_model=ReportFilterInitDTO)
def get_report_filters(request: Request) -> ReportFilterInitDTO:
    """Return all hubs (including archived) and available UC4 report types."""
    controller = _get_controller(request)
    return controller.load_report_filters()


@router.post("/reports", response_model=ManagementReportDTO)
def generate_management_report(
    criteria: ReportCriteriaDTO, request: Request
) -> ManagementReportDTO:
    """Generate and persist a UC4 management report with exact Decimal KPIs."""
    controller = _get_controller(request)
    try:
        return controller.generate_report(criteria)
    except NotFoundError as exc:
        raise HTTPException(
            status_code=404,
            detail={
                "error_code": exc.code,
                "message": exc.message,
            },
        ) from exc
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail={
                "error_code": "INVALID_DATE_RANGE",
                "message": str(exc),
            },
        ) from exc


@router.get("/reports/{report_id}/export")
def export_management_report(
    report_id: str,
    request: Request,
    format: str = Query(default="CSV", description="Export format: CSV or PDF"),
) -> Response:
    """Download a generated management report as CSV (UTF-8 BOM) or styled A4 PDF."""
    controller = _get_controller(request)
    try:
        content_bytes, media_type, filename = controller.export_report(
            report_id=report_id, fmt=format
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail={
                "error_code": "UNSUPPORTED_FORMAT",
                "message": str(exc),
            },
        ) from exc
    except KeyError as exc:
        raise HTTPException(
            status_code=404,
            detail={
                "error_code": "REPORT_NOT_FOUND",
                "message": str(exc),
            },
        ) from exc

    return Response(
        content=content_bytes,
        media_type=media_type,
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )


@router.get("/audit-logs", response_model=list[ReportAuditLogDTO])
def list_report_audit_logs(
    request: Request,
    limit: int = Query(default=30, ge=1, le=200),
) -> list[ReportAuditLogDTO]:
    """List persisted UC4 report execution audit logs."""
    controller = _get_controller(request)
    return controller.get_report_audit_logs(limit=limit)
