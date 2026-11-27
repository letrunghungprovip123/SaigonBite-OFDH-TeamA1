"""
FastAPI Router for UC3 — Confirm or Reject an Incoming Order.
SaigonBite OFDH (Team A1) — Author: Le Trung Hung (522H0032)

Routes strictly match `docs/CONTRACTS.md` under `/api/uc3`.
"""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import JSONResponse

from src.controller.kitchen_controller import KitchenController
from src.dao.db import default_db
from src.dto.schemas import (
    KitchenOrderDTO,
    KitchenOrderDetailDTO,
    OrderDecisionDTO,
    RejectOrderRequestDTO,
)

router = APIRouter(prefix="/api/uc3", tags=["UC3 - Kitchen Order Decision"])


def _get_controller(request: Request) -> KitchenController:
    db = getattr(request.app.state, "db", None) or default_db
    return KitchenController(db=db)


@router.get("/hubs/{hub_id}/queue", response_model=list[KitchenOrderDTO])
def get_hub_queue(
    hub_id: int,
    request: Request,
    include_terminal: bool = Query(default=True),
) -> list[KitchenOrderDTO]:
    controller = _get_controller(request)
    return controller.get_incoming_queue(hub_id, include_terminal=include_terminal)


@router.get("/orders/{order_id}/details", response_model=KitchenOrderDetailDTO)
def get_order_details(order_id: int, request: Request) -> KitchenOrderDetailDTO:
    controller = _get_controller(request)
    try:
        return controller.get_order_details(order_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/orders/{order_id}/confirm", response_model=OrderDecisionDTO)
def confirm_order(order_id: int, request: Request):
    controller = _get_controller(request)
    try:
        resp = controller.confirm_order(order_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    if not resp.success:
        return JSONResponse(status_code=400, content=resp.model_dump(mode="json"))
    return resp


@router.post("/orders/{order_id}/reject", response_model=OrderDecisionDTO)
def reject_order(
    order_id: int, payload: RejectOrderRequestDTO, request: Request
):
    controller = _get_controller(request)
    try:
        resp = controller.reject_order(order_id, payload.rejection_reason)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    if not resp.success:
        return JSONResponse(status_code=400, content=resp.model_dump(mode="json"))
    return resp


@router.post("/orders/{order_id}/archive", response_model=OrderDecisionDTO)
def archive_order(order_id: int, request: Request):
    controller = _get_controller(request)
    try:
        resp = controller.archive_rejected_order(order_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    if not resp.success:
        return JSONResponse(status_code=400, content=resp.model_dump(mode="json"))
    return resp


@router.post("/orders/{order_id}/simulate-sla", response_model=KitchenOrderDTO)
def simulate_sla(order_id: int, request: Request) -> KitchenOrderDTO:
    controller = _get_controller(request)
    try:
        return controller.simulate_sla_timeout(order_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/orders/{order_id}/simulate-fulfilment", response_model=OrderDecisionDTO)
def simulate_fulfilment(
    order_id: int,
    request: Request,
    outcome: str = Query(default="DELIVERED"),
):
    controller = _get_controller(request)
    try:
        resp = controller.simulate_fulfilment(order_id, outcome=outcome)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    if not resp.success:
        return JSONResponse(status_code=400, content=resp.model_dump(mode="json"))
    return resp
