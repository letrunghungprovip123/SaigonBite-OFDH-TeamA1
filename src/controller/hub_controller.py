"""
Business Logic Controller for UC2 — Manage Hubs & Kitchen Capacity.
SaigonBite OFDH (Team A1) — Author: Le Trung Hung (522H0032).

Coordinates Hub lifecycle transitions (Active / Busy / Inactive / Archived),
capacity threshold validation (0 < busyThreshold <= maxConcurrentOrders),
active-order archive/suspend guards (FR-09), and admin audit trail queries.
"""

from __future__ import annotations

from datetime import datetime

from src.dao.db import DatabaseManager, default_db
from src.dao.hub_dao import HubDAO
from src.domain.entities import Hub, KitchenCapacity
from src.domain.enums import HubStatusEnum
from src.domain.exceptions import BusinessRuleError
from src.dto.schemas import (
    AdminAuditLogDTO,
    CapacityInputDTO,
    HubInputDTO,
    HubResponseDTO,
    HubSummaryDTO,
)


class HubController:
    """Application controller orchestrating UC2 Hub & Kitchen Capacity management."""

    def __init__(self, db: DatabaseManager = default_db) -> None:
        self.db = db
        self.hub_dao = HubDAO(db=db)

    @staticmethod
    def _to_hub_summary_dto(hub: Hub) -> HubSummaryDTO:
        return HubSummaryDTO(
            hub_id=hub.hub_id,
            hub_name=hub.hub_name,
            district=hub.district,
            address=hub.address,
            latitude=hub.latitude,
            longitude=hub.longitude,
            max_radius_km=hub.max_radius_km,
            operating_status=hub.operating_status,
            is_archived=hub.is_archived,
            max_concurrent_orders=hub.capacity.max_concurrent_orders,
            busy_threshold=hub.capacity.busy_threshold,
            active_orders_count=hub.capacity.active_orders_count,
            quiet_incentive_rate=hub.capacity.quiet_incentive_rate,
            is_quiet_kitchen=(
                hub.operating_status == HubStatusEnum.ACTIVE
                and not hub.is_archived
                and hub.capacity.is_quiet_kitchen()
            ),
            utilization_pct=round(hub.get_utilization_ratio() * 100.0, 2),
            distance_km=None,
            archive_reason=hub.archive_reason,
            updated_at=hub.updated_at,
        )

    def get_hub_list(self, status_filter: str = "ALL") -> list[HubSummaryDTO]:
        """Return list of all hubs (or filtered by operating_status)."""
        hubs = self.hub_dao.find_all_hubs(status_filter=status_filter)
        return [self._to_hub_summary_dto(hub) for hub in hubs]

    def create_hub(
        self, hub_dto: HubInputDTO, cap_dto: CapacityInputDTO
    ) -> HubResponseDTO:
        """Create a new Hub with initial KitchenCapacity (active_orders_count=0, status=Active)."""
        hub_name = hub_dto.hub_name.strip()
        if self.hub_dao.exists_by_name(hub_name):
            return HubResponseDTO(
                success=False,
                hub=None,
                error_code="DUPLICATE_HUB_NAME",
                message=f"A Hub named '{hub_name}' already exists.",
            )

        capacity = KitchenCapacity(
            max_concurrent_orders=cap_dto.max_concurrent_orders,
            busy_threshold=cap_dto.busy_threshold,
            active_orders_count=0,
            quiet_incentive_rate=cap_dto.quiet_incentive_rate,
        )
        if not capacity.validate_thresholds():
            return HubResponseDTO(
                success=False,
                hub=None,
                error_code="INVALID_CAPACITY_THRESHOLDS",
                message=(
                    "Invalid capacity thresholds: require "
                    "0 < busy_threshold <= max_concurrent_orders and "
                    "0.0 <= quiet_incentive_rate <= 0.50."
                ),
            )

        hub = Hub(
            hub_name=hub_name,
            district=hub_dto.district.strip(),
            address=hub_dto.address.strip(),
            latitude=hub_dto.latitude,
            longitude=hub_dto.longitude,
            max_radius_km=hub_dto.max_radius_km,
            operating_status=HubStatusEnum.ACTIVE,
            is_archived=False,
            archive_reason=None,
            updated_at=datetime.now(),
            capacity=capacity,
        )
        new_hub_id = self.hub_dao.insert_hub(hub)
        created = self.hub_dao.find_hub_by_id(new_hub_id) or hub
        return HubResponseDTO(
            success=True,
            hub=self._to_hub_summary_dto(created),
            error_code=None,
            message=f"Hub '{created.hub_name}' created successfully.",
        )

    def update_hub_capacity(
        self, hub_id: int, hub_dto: HubInputDTO, cap_dto: CapacityInputDTO
    ) -> HubResponseDTO:
        """Update Hub profile and KitchenCapacity thresholds, re-evaluating Active/Busy status."""
        hub = self.hub_dao.find_hub_by_id(hub_id)
        if hub is None:
            return HubResponseDTO(
                success=False,
                hub=None,
                error_code="HUB_NOT_FOUND",
                message=f"Hub #{hub_id} was not found.",
            )

        if hub.is_archived or hub.operating_status == HubStatusEnum.ARCHIVED:
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="HUB_ARCHIVED",
                message=f"Hub '{hub.hub_name}' is archived and cannot be modified.",
            )

        new_name = hub_dto.hub_name.strip()
        if self.hub_dao.exists_by_name(new_name, exclude_hub_id=hub_id):
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="DUPLICATE_HUB_NAME",
                message=f"Another Hub named '{new_name}' already exists.",
            )

        old_max = hub.capacity.max_concurrent_orders
        old_busy = hub.capacity.busy_threshold
        old_status = hub.operating_status.value

        if cap_dto.max_concurrent_orders < hub.capacity.active_orders_count:
            raise BusinessRuleError(
                code="MAX_BELOW_ACTIVE_LOAD",
                message=(
                    f"Cannot set max_concurrent_orders ({cap_dto.max_concurrent_orders}) "
                    f"below current active_orders_count ({hub.capacity.active_orders_count}) "
                    f"for Hub '{hub.hub_name}'."
                ),
            )

        if not hub.capacity.update_thresholds(
            max_orders=cap_dto.max_concurrent_orders,
            busy_limit=cap_dto.busy_threshold,
            incentive=cap_dto.quiet_incentive_rate,
        ):
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="INVALID_CAPACITY_THRESHOLDS",
                message=(
                    "Invalid capacity thresholds: require "
                    "0 < busy_threshold <= max_concurrent_orders and "
                    "0.0 <= quiet_incentive_rate <= 0.50."
                ),
            )

        hub.update_profile(
            hub_name=new_name,
            district=hub_dto.district,
            address=hub_dto.address,
            latitude=hub_dto.latitude,
            longitude=hub_dto.longitude,
            max_radius_km=hub_dto.max_radius_km,
        )
        hub.evaluate_operating_status()

        audit_detail = (
            f"Updated Hub '{hub.hub_name}' "
            f"(max: {old_max}->{hub.capacity.max_concurrent_orders}, "
            f"busy: {old_busy}->{hub.capacity.busy_threshold}, "
            f"quiet: {int(round(hub.capacity.quiet_incentive_rate * 100))}%, "
            f"status: {old_status}->{hub.operating_status.value})"
        )
        self.hub_dao.update_hub_and_capacity(hub, audit_detail=audit_detail)
        updated = self.hub_dao.find_hub_by_id(hub_id) or hub
        return HubResponseDTO(
            success=True,
            hub=self._to_hub_summary_dto(updated),
            error_code=None,
            message=(
                f"Hub '{updated.hub_name}' updated successfully "
                f"(status: {updated.operating_status.value})."
            ),
        )

    def suspend_hub(self, hub_id: int, reason: str) -> HubResponseDTO:
        """Transition Hub -> Inactive when active_orders_count == 0."""
        hub = self.hub_dao.find_hub_by_id(hub_id)
        if hub is None:
            return HubResponseDTO(
                success=False,
                hub=None,
                error_code="HUB_NOT_FOUND",
                message=f"Hub #{hub_id} was not found.",
            )

        if not reason or not reason.strip():
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="MISSING_SUSPEND_REASON",
                message="Suspension reason must not be empty.",
            )

        if hub.is_archived or hub.operating_status == HubStatusEnum.ARCHIVED:
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="HUB_ARCHIVED",
                message=f"Cannot suspend archived Hub '{hub.hub_name}'.",
            )

        if hub.capacity.get_active_orders_count() > 0:
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="ACTIVE_ORDERS_EXIST",
                message=(
                    f"Cannot suspend Hub '{hub.hub_name}' while "
                    f"{hub.capacity.get_active_orders_count()} active order(s) are in progress."
                ),
            )

        try:
            hub.suspend_hub(reason)
        except ValueError as exc:
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="SUSPEND_FAILED",
                message=str(exc),
            )

        audit_detail = f"Suspended Hub '{hub.hub_name}': {reason.strip()}"
        self.hub_dao.update_hub_status(
            hub, action="SUSPEND_HUB", audit_detail=audit_detail
        )
        updated = self.hub_dao.find_hub_by_id(hub_id) or hub
        return HubResponseDTO(
            success=True,
            hub=self._to_hub_summary_dto(updated),
            error_code=None,
            message=f"Hub '{updated.hub_name}' suspended (Inactive).",
        )

    def activate_hub(self, hub_id: int) -> HubResponseDTO:
        """Transition Inactive Hub -> Active (or Busy if active load >= busy_threshold)."""
        hub = self.hub_dao.find_hub_by_id(hub_id)
        if hub is None:
            return HubResponseDTO(
                success=False,
                hub=None,
                error_code="HUB_NOT_FOUND",
                message=f"Hub #{hub_id} was not found.",
            )

        if hub.is_archived or hub.operating_status == HubStatusEnum.ARCHIVED:
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="HUB_ARCHIVED",
                message=f"Cannot activate archived Hub '{hub.hub_name}'.",
            )

        if hub.operating_status != HubStatusEnum.INACTIVE:
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="HUB_ALREADY_ACTIVE",
                message=(
                    f"Hub '{hub.hub_name}' is already '{hub.operating_status.value}' "
                    "and does not require activation."
                ),
            )

        try:
            hub.activate_hub()
            hub.archive_reason = None
        except ValueError as exc:
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="INVALID_CAPACITY_THRESHOLDS",
                message=str(exc),
            )

        audit_detail = (
            f"Activated Hub '{hub.hub_name}' -> {hub.operating_status.value}"
        )
        self.hub_dao.update_hub_status(
            hub, action="ACTIVATE_HUB", audit_detail=audit_detail
        )
        updated = self.hub_dao.find_hub_by_id(hub_id) or hub
        return HubResponseDTO(
            success=True,
            hub=self._to_hub_summary_dto(updated),
            error_code=None,
            message=(
                f"Hub '{updated.hub_name}' activated "
                f"({updated.operating_status.value})."
            ),
        )

    def archive_hub(self, hub_id: int, archive_reason: str) -> HubResponseDTO:
        """Permanently archive a Hub when active_orders_count == 0 and reason is non-empty (FR-09)."""
        hub = self.hub_dao.find_hub_by_id(hub_id)
        if hub is None:
            return HubResponseDTO(
                success=False,
                hub=None,
                error_code="HUB_NOT_FOUND",
                message=f"Hub #{hub_id} was not found.",
            )

        if not archive_reason or not archive_reason.strip():
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="MISSING_ARCHIVE_REASON",
                message="Archive reason must not be empty.",
            )

        if hub.is_archived or hub.operating_status == HubStatusEnum.ARCHIVED:
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="HUB_ARCHIVED",
                message=f"Hub '{hub.hub_name}' is already archived.",
            )

        if not hub.can_be_archived():
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="ACTIVE_ORDERS_EXIST",
                message=(
                    f"Cannot archive Hub '{hub.hub_name}' while "
                    f"{hub.capacity.get_active_orders_count()} active order(s) exist (FR-09)."
                ),
            )

        try:
            hub.mark_as_archived(archive_reason)
        except ValueError as exc:
            return HubResponseDTO(
                success=False,
                hub=self._to_hub_summary_dto(hub),
                error_code="ARCHIVE_FAILED",
                message=str(exc),
            )

        self.hub_dao.archive_hub_record(
            hub_id=hub.hub_id,
            reason=hub.archive_reason or archive_reason.strip(),
            updated_at=hub.updated_at.isoformat(timespec="seconds"),
        )
        updated = self.hub_dao.find_hub_by_id(hub_id) or hub
        return HubResponseDTO(
            success=True,
            hub=self._to_hub_summary_dto(updated),
            error_code=None,
            message=f"Hub '{updated.hub_name}' archived successfully.",
        )

    def get_audit_logs(self, limit: int = 50) -> list[AdminAuditLogDTO]:
        """Return recent UC2 administrative audit log records."""
        rows = self.hub_dao.get_admin_audit_logs(limit=limit)
        return [
            AdminAuditLogDTO(
                audit_id=int(r["audit_id"]),
                hub_id=int(r["hub_id"]),
                action=str(r["action"]),
                actor_id=str(r["actor_id"]),
                details=str(r["details"]),
                created_at=datetime.fromisoformat(str(r["created_at"])),
            )
            for r in rows
        ]
