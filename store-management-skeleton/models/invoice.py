"""Invoice and invoice item model definitions."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class InvoiceItem:
    """Represent one line item in an invoice."""

    id: Optional[int] = None
    invoice_id: Optional[int] = None
    product_id: int = 0
    quantity: int = 0
    unit_price: float = 0.0
    line_total: float = 0.0
    line_cost: float = 0.0
    line_profit: float = 0.0


@dataclass
class Invoice:
    """Represent a sales invoice."""

    id: Optional[int] = None
    invoice_no: str = ""
    employee_id: Optional[int] = None
    customer_name: str = ""
    invoice_date: str = ""
    total_amount: float = 0.0
    total_cost: float = 0.0
    total_profit: float = 0.0
    items: list[InvoiceItem] = field(default_factory=list)
