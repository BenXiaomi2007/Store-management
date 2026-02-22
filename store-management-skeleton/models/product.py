"""Product model definitions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Product:
    """Represent a product in the store catalog."""

    id: Optional[int] = None
    product_code: str = ""
    product_name: str = ""
    unit: str = "pcs"
    selling_price: float = 0.0
    is_active: bool = True
