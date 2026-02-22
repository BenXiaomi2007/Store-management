"""Batch model definitions for stock-in and FIFO inventory."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Batch:
    """Represent an inventory batch for a specific product."""

    id: Optional[int] = None
    product_id: int = 0
    batch_code: str = ""
    quantity_received: int = 0
    quantity_remaining: int = 0
    unit_cost: float = 0.0
    received_date: str = ""
