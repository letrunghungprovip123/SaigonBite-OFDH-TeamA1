"""
FastAPI Router for UC2 — Manage Hubs & Kitchen Capacity (/api/uc2).
SaigonBite OFDH (Team A1) — Author: Le Trung Hung (522H0032).
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query, Request
from fastapi.responses import JSONResponse

from src.controller.hub_controller import HubController
from src.dao.db import default_db
from src.domain.exceptions import BusinessRuleError
from src.dto.schemas import (
    AdminAuditLogDTO,
    ArchiveHubRequestDTO,
    CreateHubRequestDTO,
    HubResponseDTO,
    HubSummaryDTO,
    SuspendHubRequestDTO,
    UpdateHubRequestDTO,
)

router = APIRouter(prefix="/api/uc2", tags=["UC2 - Manage Hubs & Capacity"])


def get_hub_controller(request: Request) -> HubController:
    """Resolve HubController using request.app.state.db if present, else default_db."""
    db = getattr(request.app.state, "db", None) or default_db
    return HubController(db=db)


def _format_hub_response(resp: HubResponseDTO) -> HubResponseDTO | JSONResponse:
    """Return HTTP 200 on success, 404 on HUB_NOT_FOUND, or 400 on domain/validation error."""
    if resp.success:
        return resp
    status_code = 404 if resp.error_code == "HUB_NOT_FOUND" else 400
    return JSONResponse(
        status_code=status_code,
        content=resp.model_dump(mode="json"),
    )


@router.get("/hubs", response_model=list[HubSummaryDTO])
def list_hubs(
    status_filter: str = Query(default="ALL"),
    controller: HubController = Depends(get_hub_controller),
) -> list[HubSummaryDTO]:
    """List all cloud-kitchen hubs (optionally filtered by operating_status)."""
    return controller.get_hub_list(status_filter=status_filter)


@router.post("/hubs", response_model=HubResponseDTO)
def create_hub(
    payload: CreateHubRequestDTO,
    controller: HubController = Depends(get_hub_controller),
) -> HubResponseDTO | JSONResponse:
    """Register a new cloud-kitchen Hub and its KitchenCapacity configuration."""
    resp = controller.create_hub(hub_dto=payload.hub, cap_dto=payload.capacity)
    return _format_hub_response(resp)


@router.put("/hubs/{hub_id}", response_model=HubResponseDTO)
def update_hub(
    hub_id: int,
    payload: UpdateHubRequestDTO,
    controller: HubController = Depends(get_hub_controller),
) -> HubResponseDTO | JSONResponse:
    """Update an existing Hub's profile and KitchenCapacity thresholds."""
    try:
        resp = controller.update_hub_capacity(
            hub_id=hub_id,
            hub_dto=payload.hub,
            cap_dto=payload.capacity,
        )
    except BusinessRuleError as exc:
        return _format_hub_response(
            HubResponseDTO(
                success=False,
                hub=None,
                error_code=exc.code,
                message=exc.message,
            )
        )
    return _format_hub_response(resp)


@router.post("/hubs/{hub_id}/suspend", response_model=HubResponseDTO)
def suspend_hub(
    hub_id: int,
    payload: SuspendHubRequestDTO,
    controller: HubController = Depends(get_hub_controller),
) -> HubResponseDTO | JSONResponse:
    """Suspend a Hub (Active/Busy -> Inactive) when active_orders_count == 0."""
    resp = controller.suspend_hub(hub_id=hub_id, reason=payload.reason)
    return _format_hub_response(resp)


@router.post("/hubs/{hub_id}/activate", response_model=HubResponseDTO)
def activate_hub(
    hub_id: int,
    controller: HubController = Depends(get_hub_controller),
) -> HubResponseDTO | JSONResponse:
    """Activate an Inactive Hub (Inactive -> Active or Busy based on current load)."""
    resp = controller.activate_hub(hub_id=hub_id)
    return _format_hub_response(resp)


@router.post("/hubs/{hub_id}/archive", response_model=HubResponseDTO)
def archive_hub(
    hub_id: int,
    payload: ArchiveHubRequestDTO,
    controller: HubController = Depends(get_hub_controller),
) -> HubResponseDTO | JSONResponse:
    """Permanently archive a Hub (FR-09: allowed only when active_orders_count == 0)."""
    resp = controller.archive_hub(
        hub_id=hub_id,
        archive_reason=payload.archive_reason,
    )
    return _format_hub_response(resp)


@router.get("/audit-logs", response_model=list[AdminAuditLogDTO])
def list_audit_logs(
    limit: int = Query(default=50, ge=1, le=500),
    controller: HubController = Depends(get_hub_controller),
) -> list[AdminAuditLogDTO]:
    """Return recent UC2 administrative audit log entries."""
    return controller.get_audit_logs(limit=limit)
