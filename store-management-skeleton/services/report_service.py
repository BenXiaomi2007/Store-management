"""Business logic for sales and profitability reports."""

from __future__ import annotations

from typing import Any


class ReportService:
    """Generate revenue/profit summaries for reporting screens."""

    def __init__(self, db_manager: Any) -> None:
        """Initialize report service with database dependency."""
        self.db = db_manager

    def revenue_by_day(self, date_from: str, date_to: str) -> list[dict]:
        """Return daily revenue summary between two dates."""
        pass

    def revenue_by_month(self, month: str) -> dict:
        """Return revenue and profit summary for a month (YYYY-MM)."""
        pass

    def top_selling_products(self, date_from: str, date_to: str, limit: int = 10) -> list[dict]:
        """Return top-selling products for a date range."""
        pass
