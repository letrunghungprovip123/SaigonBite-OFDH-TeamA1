"""
FastAPI Routes for UC1 (Place an Order) and Reference Catalogue — SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Exports:
- `router`: `/api/uc1` endpoints
- `catalog_router`: `/api/catalog` endpoints
"""

from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request

from src.controller.order_controller import OrderController
from src.dao.db import default_db
from src.domain.exceptions import BusinessRuleError, NotFoundError
from src.dto.schemas import (
    ApplyVoucherRequestDTO,
    MenuItemDTO,
    OrderConfirmationDTO,
    QuoteDTO,
    QuoteRequestDTO,
    RetryPaymentRequestDTO,
    SubmitOrderRequestDTO,
)

router = APIRouter(prefix="/api/uc1", tags=["UC1 - Place an Order"])
catalog_router = APIRouter(prefix="/api/catalog", tags=["Reference Catalogue"])


def _get_controller(request: Request) -> OrderController:
    db = getattr(request.app.state, "db", None) or default_db
    return OrderController(db=db)


# ============================================================================
# Reference Catalogue Endpoints (`/api/catalog`)
# ============================================================================
@catalog_router.get("/hubs/{hub_id}/menu", response_model=list[MenuItemDTO])
def get_hub_menu(hub_id: int, request: Request) -> list[MenuItemDTO]:
    controller = _get_controller(request)
    return controller.get_hub_menu(hub_id)


@catalog_router.get("/vouchers", response_model=list[dict])
def list_vouchers(request: Request) -> list[dict]:
    controller = _get_controller(request)
    return controller.list_vouchers()


# ============================================================================
# UC1 — Place an Order Endpoints (`/api/uc1`)
# ============================================================================
@router.post("/quotations", response_model=QuoteDTO)
def create_quotation(req: QuoteRequestDTO, request: Request) -> QuoteDTO:
    controller = _get_controller(request)
    return controller.request_quotation(req)


@router.get("/orders/pending-payment", response_model=list[OrderConfirmationDTO])
def list_pending_payment_orders(request: Request) -> list[OrderConfirmationDTO]:
    controller = _get_controller(request)
    return controller.get_pending_payment_orders()


@router.post("/orders/{order_id}/voucher", response_model=QuoteDTO)
def apply_voucher(
    order_id: int, req: ApplyVoucherRequestDTO, request: Request
) -> QuoteDTO:
    controller = _get_controller(request)
    try:
        return controller.apply_voucher(order_id, req.voucher_code)
    except LookupError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/orders/{order_id}/submit", response_model=OrderConfirmationDTO)
def submit_order(
    order_id: int, req: SubmitOrderRequestDTO, request: Request
) -> OrderConfirmationDTO:
    controller = _get_controller(request)
    try:
        return controller.submit_order(order_id, req)
    except NotFoundError as exc:
        raise HTTPException(
            status_code=404,
            detail={"error_code": exc.code, "message": exc.message},
        ) from exc
    except BusinessRuleError as exc:
        raise HTTPException(
            status_code=400,
            detail={"error_code": exc.code, "message": exc.message},
        ) from exc
    except LookupError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/orders/{order_id}/retry-payment", response_model=OrderConfirmationDTO)
def retry_payment(
    order_id: int, req: RetryPaymentRequestDTO, request: Request
) -> OrderConfirmationDTO:
    controller = _get_controller(request)
    try:
        return controller.retry_online_payment(order_id, req)
    except LookupError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
