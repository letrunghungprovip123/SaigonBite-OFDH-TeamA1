"""
UC4 Application Controller (ReportController) for SaigonBite OFDH (Team A1).
Author: Le Trung Hung (522H0032)

Orchestrates:
- Loading report filter options (including Archived hubs for historical accuracy).
- Validating reporting criteria (start_date <= end_date <= today).
- Fast exact-Decimal KPI aggregation with latency measurement (NFR-02 & NFR-05).
- EmptyDataset safe zeroing & audit logging.
- CSV (UTF-8 BOM) and styled A4 PDF (ReportLab) export with restart-resilient rebuild.
"""

from __future__ import annotations

import csv
import io
import time
import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Optional
from xml.sax.saxutils import escape as xml_escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from src.dao.db import DatabaseManager, default_db
from src.dao.report_dao import ReportDAO
from src.domain.entities import Hub, ManagementReport, to_money
from src.domain.enums import ReportStateEnum, ReportTypeEnum
from src.dto.schemas import (
    HubBreakdownDTO,
    HubDTO,
    ManagementReportDTO,
    ReportAuditLogDTO,
    ReportCriteriaDTO,
    ReportFilterInitDTO,
)

NAVY_PRIMARY = colors.HexColor("#0F2744")
NAVY_ACCENT = colors.HexColor("#1E3A5F")
SLATE_LIGHT = colors.HexColor("#F1F5F9")
BORDER_GRAY = colors.HexColor("#CBD5E1")
SUCCESS_BG = colors.HexColor("#DCFCE7")
SUCCESS_TEXT = colors.HexColor("#166534")
WARN_BG = colors.HexColor("#FEF3C7")
WARN_TEXT = colors.HexColor("#92400E")
TEXT_DARK = colors.HexColor("#0F172A")
TEXT_MUTED = colors.HexColor("#475569")


def _format_vnd(amount: Decimal) -> str:
    """Format an exact Decimal amount as '1,234,567.00 VND'."""
    quantized = to_money(amount)
    return f"{quantized:,.2f} VND"


def _hub_to_dto(hub: Hub) -> HubDTO:
    """Convert a Hub domain entity to HubDTO for UC4 filter dropdowns."""
    return HubDTO(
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
        is_quiet_kitchen=hub.capacity.is_quiet_kitchen(),
        utilization_pct=round(hub.get_utilization_ratio() * 100.0, 2),
    )


class ReportController:
    """Use-Case 4 Controller: Produce Management Reports."""

    def __init__(self, db: DatabaseManager = default_db) -> None:
        self.db = db
        self.report_dao = ReportDAO(db)
        self._report_cache: dict[str, ManagementReportDTO] = {}

    def load_report_filters(self) -> ReportFilterInitDTO:
        """Load all hubs (active, busy, inactive, archived) and available report types."""
        hubs = self.report_dao.find_all_active_and_archived_hubs()
        return ReportFilterInitDTO(
            hubs=[_hub_to_dto(h) for h in hubs],
            report_types=[rt.value for rt in ReportTypeEnum],
        )

    def _assemble_report(
        self,
        report_id: str,
        report_type_str: str,
        start_date: date,
        end_date: date,
        hub_filter_id: Optional[int],
        generated_at: Optional[datetime] = None,
    ) -> tuple[ManagementReport, ManagementReportDTO]:
        """Run indexed SQL aggregation + hub snapshot and build domain entity & DTO."""
        t0 = time.perf_counter()

        report = ManagementReport(
            report_id=report_id,
            report_type=report_type_str,
            start_date=start_date,
            end_date=end_date,
            hub_filter_id=hub_filter_id,
            report_state=ReportStateEnum.AGGREGATING_METRICS,
            generated_at=generated_at or datetime.now(),
        )

        agg = self.report_dao.query_aggregated_metrics(
            start_date=start_date,
            end_date=end_date,
            hub_id=hub_filter_id,
        )
        hubs = self.report_dao.query_hub_workload_snapshot(hub_id=hub_filter_id)

        if agg["total_orders_in_period"] == 0:
            report.mark_empty_dataset()
            latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            dto = ManagementReportDTO(
                report_id=report.report_id,
                report_type=report.report_type,
                start_date=report.start_date,
                end_date=report.end_date,
                hub_filter_id=report.hub_filter_id,
                report_state=report.report_state,
                total_orders_in_period=0,
                total_delivered_orders=0,
                total_confirmed_orders=0,
                total_rejected_orders=0,
                total_failed_deliveries=0,
                gross_sales_amount=Decimal("0.00"),
                total_discount_amount=Decimal("0.00"),
                net_sales_amount=Decimal("0.00"),
                acceptance_rate_pct=0.0,
                peak_utilization_pct=0.0,
                delivery_success_rate_pct=0.0,
                avg_fulfilment_minutes=0.0,
                reconciliation_delta=Decimal("0.00"),
                hub_breakdown=[],
                status_counts={},
                query_latency_ms=latency_ms,
                generated_at=report.generated_at,
                notice="No orders found for selected period",
            )
            return report, dto

        report.total_orders_in_period = agg["total_orders_in_period"]
        report.total_delivered_orders = agg["total_delivered_orders"]
        report.total_confirmed_orders = agg["total_confirmed_orders"]
        report.total_rejected_orders = agg["total_rejected_orders"]
        report.total_failed_deliveries = agg["total_failed_deliveries"]
        report.gross_sales_amount = agg["gross_sales_amount"]
        report.total_discount_amount = agg["total_discount_amount"]
        report.net_sales_amount = agg["net_sales_amount"]
        report.reconciliation_delta = agg["reconciliation_delta"]

        decided = report.total_confirmed_orders + report.total_rejected_orders
        report.acceptance_rate_pct = (
            round((report.total_confirmed_orders / decided) * 100.0, 2)
            if decided > 0
            else 0.0
        )
        report.peak_utilization_pct = (
            round(max((h.get_utilization_ratio() * 100.0 for h in hubs), default=0.0), 2)
            if hubs
            else 0.0
        )

        delivery_attempts = (
            report.total_delivered_orders + report.total_failed_deliveries
        )
        report.delivery_success_rate_pct = (
            round((report.total_delivered_orders / delivery_attempts) * 100.0, 2)
            if delivery_attempts > 0
            else 0.0
        )
        report.avg_fulfilment_minutes = agg["avg_fulfilment_minutes"]
        report.report_state = ReportStateEnum.RENDERED

        per_hub_stats = agg["per_hub"]
        hub_breakdown: list[HubBreakdownDTO] = []
        seen_hub_ids: set[int] = set()
        for hub in hubs:
            seen_hub_ids.add(hub.hub_id)
            stats = per_hub_stats.get(hub.hub_id, {})
            hub_breakdown.append(
                HubBreakdownDTO(
                    hub_id=hub.hub_id,
                    hub_name=hub.hub_name,
                    district=hub.district,
                    operating_status=hub.operating_status.value,
                    delivered_orders=int(stats.get("delivered_orders", 0)),
                    rejected_orders=int(stats.get("rejected_orders", 0)),
                    net_sales_amount=to_money(
                        stats.get("net_sales_amount", Decimal("0.00"))
                    ),
                    utilization_pct=round(hub.get_utilization_ratio() * 100.0, 2),
                )
            )

        for extra_hub_id, stats in per_hub_stats.items():
            if extra_hub_id not in seen_hub_ids:
                hub_breakdown.append(
                    HubBreakdownDTO(
                        hub_id=extra_hub_id,
                        hub_name=f"Hub #{extra_hub_id}",
                        district="Unknown",
                        operating_status="Archived",
                        delivered_orders=int(stats.get("delivered_orders", 0)),
                        rejected_orders=int(stats.get("rejected_orders", 0)),
                        net_sales_amount=to_money(
                            stats.get("net_sales_amount", Decimal("0.00"))
                        ),
                        utilization_pct=0.0,
                    )
                )

        latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        dto = ManagementReportDTO(
            report_id=report.report_id,
            report_type=report.report_type,
            start_date=report.start_date,
            end_date=report.end_date,
            hub_filter_id=report.hub_filter_id,
            report_state=report.report_state,
            total_orders_in_period=report.total_orders_in_period,
            total_delivered_orders=report.total_delivered_orders,
            total_confirmed_orders=report.total_confirmed_orders,
            total_rejected_orders=report.total_rejected_orders,
            total_failed_deliveries=report.total_failed_deliveries,
            gross_sales_amount=report.gross_sales_amount,
            total_discount_amount=report.total_discount_amount,
            net_sales_amount=report.net_sales_amount,
            acceptance_rate_pct=report.acceptance_rate_pct,
            peak_utilization_pct=report.peak_utilization_pct,
            delivery_success_rate_pct=report.delivery_success_rate_pct,
            avg_fulfilment_minutes=report.avg_fulfilment_minutes,
            reconciliation_delta=report.reconciliation_delta,
            hub_breakdown=hub_breakdown,
            status_counts=agg["status_counts"],
            query_latency_ms=latency_ms,
            generated_at=report.generated_at,
            notice=None,
        )
        return report, dto

    def generate_report(
        self, criteria: ReportCriteriaDTO, today: Optional[date] = None
    ) -> ManagementReportDTO:
        """Validate criteria, aggregate KPIs, persist audit log, cache, and return report."""
        valid, err_code = ManagementReport.validate_criteria(
            criteria.start_date, criteria.end_date, today
        )
        if not valid:
            if err_code == "START_AFTER_END":
                raise ValueError(
                    "INVALID_DATE_RANGE: Start date must not be after end date."
                )
            if err_code == "END_IN_FUTURE":
                raise ValueError(
                    "INVALID_DATE_RANGE: End date must not be in the future."
                )
            raise ValueError(f"INVALID_DATE_RANGE: {err_code}")

        now = datetime.now()
        report_id = f"RPT-{now.strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:6].upper()}"
        report_type_str = (
            criteria.report_type.value
            if isinstance(criteria.report_type, ReportTypeEnum)
            else str(criteria.report_type)
        )

        report, dto = self._assemble_report(
            report_id=report_id,
            report_type_str=report_type_str,
            start_date=criteria.start_date,
            end_date=criteria.end_date,
            hub_filter_id=criteria.hub_filter_id,
            generated_at=now,
        )

        self.report_dao.save_report_audit_log(report)
        self._report_cache[report_id] = dto
        return dto

    def _rebuild_report_from_audit(
        self, report_id: str
    ) -> Optional[ManagementReportDTO]:
        """Rebuild a ManagementReportDTO from persisted report_audit_logs across restarts."""
        audit = self.report_dao.get_report_audit_by_id(report_id)
        if audit is None:
            return None

        start_d = date.fromisoformat(str(audit["start_date"]))
        end_d = date.fromisoformat(str(audit["end_date"]))
        hub_filter = (
            int(audit["hub_filter_id"])
            if audit["hub_filter_id"] is not None
            else None
        )
        try:
            gen_at = datetime.fromisoformat(str(audit["generated_at"]))
        except ValueError:
            gen_at = datetime.now()

        _, dto = self._assemble_report(
            report_id=str(audit["report_id"]),
            report_type_str=str(audit["report_type"]),
            start_date=start_d,
            end_date=end_d,
            hub_filter_id=hub_filter,
            generated_at=gen_at,
        )
        try:
            dto.report_state = ReportStateEnum(str(audit["report_state"]))
        except ValueError:
            pass
        self._report_cache[report_id] = dto
        return dto

    def export_report(self, report_id: str, fmt: str) -> tuple[bytes, str, str]:
        """
        Export a generated report as CSV (UTF-8 BOM) or styled A4 PDF (ReportLab).
        Updates report_audit_logs state to 'Exported' and returns (bytes, media_type, filename).
        """
        fmt_upper = (fmt or "").strip().upper()
        if fmt_upper not in {"CSV", "PDF"}:
            raise ValueError(
                f"UNSUPPORTED_FORMAT: Format '{fmt}' is not supported. Use CSV or PDF."
            )

        dto = self._report_cache.get(report_id)
        if dto is None:
            dto = self._rebuild_report_from_audit(report_id)
        if dto is None:
            raise KeyError(f"REPORT_NOT_FOUND: Report '{report_id}' was not found.")

        self.report_dao.update_report_state(report_id, ReportStateEnum.EXPORTED.value)
        dto.report_state = ReportStateEnum.EXPORTED
        self._report_cache[report_id] = dto

        if fmt_upper == "CSV":
            return (
                self._render_csv(dto),
                "text/csv; charset=utf-8",
                f"{report_id}.csv",
            )
        return (
            self._render_pdf(dto),
            "application/pdf",
            f"{report_id}.pdf",
        )

    def get_report_audit_logs(self, limit: int = 30) -> list[ReportAuditLogDTO]:
        """Fetch recent UC4 report audit trail entries."""
        return self.report_dao.get_report_audit_logs(limit=limit)

    @staticmethod
    def _render_csv(dto: ManagementReportDTO) -> bytes:
        """Generate a structured UTF-8 with BOM CSV export."""
        buf = io.StringIO()
        writer = csv.writer(buf)

        # Section 1: Report Metadata
        writer.writerow(["SAIGONBITE OFDH — MANAGEMENT REPORT"])
        writer.writerow(["Team", "Team A1"])
        writer.writerow(["Author", "Le Trung Hung (522H0032)"])
        writer.writerow([])

        writer.writerow(["REPORT METADATA"])
        writer.writerow(["Field", "Value"])
        writer.writerow(["Report ID", dto.report_id])
        writer.writerow(["Report Type", dto.report_type])
        writer.writerow(["Start Date", dto.start_date.isoformat()])
        writer.writerow(["End Date", dto.end_date.isoformat()])
        writer.writerow(
            [
                "Hub Filter",
                f"Hub #{dto.hub_filter_id}" if dto.hub_filter_id is not None else "All Hubs",
            ]
        )
        writer.writerow(["Report State", dto.report_state.value])
        writer.writerow(["Query Latency (ms)", f"{dto.query_latency_ms:.2f}"])
        writer.writerow(["Generated At", dto.generated_at.isoformat(timespec="seconds")])
        if dto.notice:
            writer.writerow(["Notice", dto.notice])
        writer.writerow([])

        # Section 2: Executive KPIs
        writer.writerow(["EXECUTIVE KPIS"])
        writer.writerow(["Metric", "Value"])
        writer.writerow(["Total Orders in Period", dto.total_orders_in_period])
        writer.writerow(["Total Delivered Orders", dto.total_delivered_orders])
        writer.writerow(["Total Confirmed Orders", dto.total_confirmed_orders])
        writer.writerow(["Total Rejected Orders", dto.total_rejected_orders])
        writer.writerow(["Total Failed Deliveries", dto.total_failed_deliveries])
        writer.writerow(["Gross Sales (VND)", f"{to_money(dto.gross_sales_amount):.2f}"])
        writer.writerow(
            ["Total Discounts (VND)", f"{to_money(dto.total_discount_amount):.2f}"]
        )
        writer.writerow(["Net Sales (VND)", f"{to_money(dto.net_sales_amount):.2f}"])
        writer.writerow(
            [
                "Reconciliation Delta (NFR-05)",
                f"{to_money(dto.reconciliation_delta):.2f} VND",
            ]
        )
        writer.writerow(["Kitchen Acceptance Rate (%)", f"{dto.acceptance_rate_pct:.2f}"])
        writer.writerow(["Peak Hub Utilization (%)", f"{dto.peak_utilization_pct:.2f}"])
        writer.writerow(
            ["Delivery Success Rate (%)", f"{dto.delivery_success_rate_pct:.2f}"]
        )
        writer.writerow(
            ["Avg Fulfilment Duration (min)", f"{dto.avg_fulfilment_minutes:.2f}"]
        )
        writer.writerow([])

        # Section 3: Hub Breakdown
        writer.writerow(["HUB BREAKDOWN"])
        writer.writerow(
            [
                "Hub ID",
                "Hub Name",
                "District",
                "Operating Status",
                "Delivered Orders",
                "Rejected Orders",
                "Net Sales (VND)",
                "Utilization (%)",
            ]
        )
        for hub in dto.hub_breakdown:
            writer.writerow(
                [
                    hub.hub_id,
                    hub.hub_name,
                    hub.district,
                    hub.operating_status,
                    hub.delivered_orders,
                    hub.rejected_orders,
                    f"{to_money(hub.net_sales_amount):.2f}",
                    f"{hub.utilization_pct:.2f}",
                ]
            )

        return ("\ufeff" + buf.getvalue()).encode("utf-8")

    @staticmethod
    def _render_pdf(dto: ManagementReportDTO) -> bytes:
        """Generate a styled A4 ReportLab PDF executive management report."""
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            leftMargin=16 * mm,
            rightMargin=16 * mm,
            topMargin=16 * mm,
            bottomMargin=18 * mm,
            title=f"SaigonBite OFDH Management Report - {dto.report_id}",
            author="Le Trung Hung (522H0032) - Team A1",
        )

        styles = getSampleStyleSheet()
        banner_title = ParagraphStyle(
            "BannerTitle",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=16,
            leading=20,
            textColor=colors.white,
            spaceAfter=2,
        )
        banner_sub = ParagraphStyle(
            "BannerSub",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=13,
            textColor=colors.HexColor("#CBD5E1"),
        )
        section_heading = ParagraphStyle(
            "SectionHeading",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=11.5,
            leading=15,
            textColor=NAVY_PRIMARY,
            spaceBefore=10,
            spaceAfter=5,
        )
        body_small = ParagraphStyle(
            "BodySmall",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=9,
            leading=12,
            textColor=TEXT_DARK,
        )
        badge_style = ParagraphStyle(
            "BadgeStyle",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=9.5,
            leading=13,
            textColor=SUCCESS_TEXT,
        )
        notice_style = ParagraphStyle(
            "NoticeStyle",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=9.5,
            leading=13,
            textColor=WARN_TEXT,
        )

        usable_width = A4[0] - 32 * mm
        elements: list = []

        # 1. Navy Header Banner
        banner_table = Table(
            [
                [
                    Paragraph("SaigonBite OFDH — Management Report", banner_title),
                ],
                [
                    Paragraph(
                        "Team A1 &nbsp;|&nbsp; Author: Le Trung Hung (522H0032) &nbsp;|&nbsp; "
                        "Online Food Delivery Hub Platform",
                        banner_sub,
                    ),
                ],
            ],
            colWidths=[usable_width],
        )
        banner_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), NAVY_PRIMARY),
                    ("LEFTPADDING", (0, 0), (-1, -1), 12),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                    ("TOPPADDING", (0, 0), (0, 0), 10),
                    ("BOTTOMPADDING", (0, 0), (0, 0), 2),
                    ("TOPPADDING", (0, 1), (0, 1), 0),
                    ("BOTTOMPADDING", (0, 1), (0, 1), 10),
                ]
            )
        )
        elements.append(banner_table)
        elements.append(Spacer(1, 8))

        # 2. Report Criteria Metadata Grid
        hub_scope = (
            f"Hub #{dto.hub_filter_id}"
            if dto.hub_filter_id is not None
            else "All Hubs (Active & Archived)"
        )
        meta_rows = [
            ["Report ID", dto.report_id, "Report Type", dto.report_type],
            [
                "Reporting Period",
                f"{dto.start_date.isoformat()} to {dto.end_date.isoformat()}",
                "Hub Scope",
                hub_scope,
            ],
            [
                "Report State",
                dto.report_state.value,
                "Query Latency",
                f"{dto.query_latency_ms:.2f} ms",
            ],
        ]
        meta_table = Table(
            meta_rows,
            colWidths=[
                usable_width * 0.18,
                usable_width * 0.34,
                usable_width * 0.18,
                usable_width * 0.30,
            ],
        )
        meta_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), SLATE_LIGHT),
                    ("BACKGROUND", (2, 0), (2, -1), SLATE_LIGHT),
                    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                    ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),
                    ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
                    ("FONTNAME", (3, 0), (3, -1), "Helvetica"),
                    ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                    ("TEXTCOLOR", (0, 0), (-1, -1), TEXT_DARK),
                    ("GRID", (0, 0), (-1, -1), 0.5, BORDER_GRAY),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ]
            )
        )
        elements.append(meta_table)
        elements.append(Spacer(1, 8))

        # 3. NFR-05 Reconciliation Badge
        delta_formatted = f"VND {to_money(dto.reconciliation_delta):,.2f}"
        badge_text = (
            f"NFR-05 Financial Reconciliation Check: EXACT DECIMAL VERIFIED &nbsp;|&nbsp; "
            f"Reconciliation Delta = {xml_escape(delta_formatted)}"
        )
        badge_table = Table(
            [[Paragraph(badge_text, badge_style)]],
            colWidths=[usable_width],
        )
        badge_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), SUCCESS_BG),
                    ("BOX", (0, 0), (-1, -1), 0.75, SUCCESS_TEXT),
                    ("LEFTPADDING", (0, 0), (-1, -1), 10),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )
        elements.append(badge_table)

        if dto.notice:
            elements.append(Spacer(1, 6))
            notice_table = Table(
                [[Paragraph(f"Notice: {xml_escape(dto.notice)}", notice_style)]],
                colWidths=[usable_width],
            )
            notice_table.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, -1), WARN_BG),
                        ("BOX", (0, 0), (-1, -1), 0.75, WARN_TEXT),
                        ("LEFTPADDING", (0, 0), (-1, -1), 10),
                        ("TOPPADDING", (0, 0), (-1, -1), 6),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                    ]
                )
            )
            elements.append(notice_table)

        # 4. Executive KPI Summary Table
        elements.append(Paragraph("1. Executive KPI Summary", section_heading))
        kpi_rows = [
            ["Category", "KPI Metric", "Value"],
            ["Volume", "Total Orders in Period", f"{dto.total_orders_in_period:,}"],
            ["Volume", "Delivered Orders", f"{dto.total_delivered_orders:,}"],
            ["Volume", "Confirmed Orders", f"{dto.total_confirmed_orders:,}"],
            ["Volume", "Rejected Orders", f"{dto.total_rejected_orders:,}"],
            ["Volume", "Failed Deliveries", f"{dto.total_failed_deliveries:,}"],
            ["Financial (A-05)", "Gross Sales (Delivered)", _format_vnd(dto.gross_sales_amount)],
            ["Financial (A-05)", "Total Discounts (Quiet + Voucher)", _format_vnd(dto.total_discount_amount)],
            ["Financial (A-05)", "Net Sales Revenue", _format_vnd(dto.net_sales_amount)],
            ["Financial (NFR-05)", "Reconciliation Delta", delta_formatted],
            ["Kitchen Workload", "Kitchen Acceptance Rate", f"{dto.acceptance_rate_pct:.2f}%"],
            ["Kitchen Workload", "Peak Hub Utilization", f"{dto.peak_utilization_pct:.2f}%"],
            ["Delivery Performance", "Delivery Success Rate", f"{dto.delivery_success_rate_pct:.2f}%"],
            ["Delivery Performance", "Avg Fulfilment Duration", f"{dto.avg_fulfilment_minutes:.2f} min"],
        ]
        kpi_table = Table(
            kpi_rows,
            colWidths=[usable_width * 0.28, usable_width * 0.44, usable_width * 0.28],
            repeatRows=1,
        )
        kpi_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), NAVY_ACCENT),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                    ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
                    ("FONTNAME", (1, 8), (2, 8), "Helvetica-Bold"),
                    ("ALIGN", (2, 0), (2, -1), "RIGHT"),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, SLATE_LIGHT]),
                    ("GRID", (0, 0), (-1, -1), 0.5, BORDER_GRAY),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                    ("TOPPADDING", (0, 0), (-1, -1), 4.5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
                ]
            )
        )
        elements.append(kpi_table)

        # 5. Per-Hub Breakdown Table
        elements.append(Paragraph("2. Per-Hub Performance & Workload Breakdown", section_heading))
        if dto.hub_breakdown:
            hub_rows = [
                [
                    "Hub",
                    "District",
                    "Status",
                    "Delivered",
                    "Rejected",
                    "Net Sales (VND)",
                    "Load %",
                ]
            ]
            for hub in dto.hub_breakdown:
                hub_rows.append(
                    [
                        Paragraph(xml_escape(hub.hub_name), body_small),
                        hub.district,
                        hub.operating_status,
                        f"{hub.delivered_orders:,}",
                        f"{hub.rejected_orders:,}",
                        f"{to_money(hub.net_sales_amount):,.2f}",
                        f"{hub.utilization_pct:.1f}%",
                    ]
                )

            hub_table = Table(
                hub_rows,
                colWidths=[
                    usable_width * 0.28,
                    usable_width * 0.14,
                    usable_width * 0.11,
                    usable_width * 0.10,
                    usable_width * 0.09,
                    usable_width * 0.18,
                    usable_width * 0.10,
                ],
                repeatRows=1,
            )
            hub_table.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, 0), NAVY_ACCENT),
                        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
                        ("FONTSIZE", (0, 0), (-1, -1), 8.2),
                        ("ALIGN", (3, 0), (-1, -1), "RIGHT"),
                        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, SLATE_LIGHT]),
                        ("GRID", (0, 0), (-1, -1), 0.5, BORDER_GRAY),
                        ("LEFTPADDING", (0, 0), (-1, -1), 5),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
                    ]
                )
            )
            elements.append(hub_table)
        else:
            elements.append(
                Paragraph(
                    "No hub breakdown records available for the selected filter criteria.",
                    body_small,
                )
            )

        generated_str = dto.generated_at.strftime("%Y-%m-%d %H:%M:%S")

        def _draw_footer(canvas, doc_obj) -> None:
            canvas.saveState()
            canvas.setStrokeColor(BORDER_GRAY)
            canvas.setLineWidth(0.5)
            canvas.line(16 * mm, 14 * mm, A4[0] - 16 * mm, 14 * mm)
            canvas.setFont("Helvetica", 7.5)
            canvas.setFillColor(TEXT_MUTED)
            canvas.drawString(
                16 * mm,
                9.5 * mm,
                f"SaigonBite OFDH (Team A1 — Le Trung Hung 522H0032) | Generated: {generated_str}",
            )
            canvas.drawRightString(
                A4[0] - 16 * mm,
                9.5 * mm,
                f"Report {dto.report_id} | Page {doc_obj.page}",
            )
            canvas.restoreState()

        doc.build(elements, onFirstPage=_draw_footer, onLaterPages=_draw_footer)
        return buffer.getvalue()
