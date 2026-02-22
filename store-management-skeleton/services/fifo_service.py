"""Business logic for FIFO stock allocation and cost calculation."""

from __future__ import annotations

from typing import Any


class FIFOService:
    """Handle FIFO inventory deduction from available batches."""

    def __init__(self, db_manager: Any) -> None:
        """Initialize service with a database manager dependency."""
        self.db = db_manager

    def get_available_stock(self, product_id: int) -> int:
        """Return total remaining stock for a product across batches."""
        pass

    def allocate_batches_for_sale(self, product_id: int, quantity: int) -> list[dict]:
        """Allocate quantity from oldest batches first (FIFO).

        Returns:
            list[dict]: Allocation rows (batch_id, quantity_allocated, unit_cost, line_cost).
        """
        pass

    def apply_sale(self, product_id: int, quantity: int) -> dict:
        """Apply FIFO deduction and return cost summary for one sale line."""
        pass
