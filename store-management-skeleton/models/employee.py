"""Employee model definitions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Employee:
    """Represent an employee account and payroll settings."""

    id: Optional[int] = None
    employee_code: str = ""
    full_name: str = ""
    role: str = "Staff"
    daily_wage: float = 0.0
    profit_share_percent: float = 0.0
    is_active: bool = True
