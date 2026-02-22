"""Attendance model definitions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Attendance:
    """Represent one attendance record for an employee."""

    id: Optional[int] = None
    employee_id: int = 0
    work_date: str = ""
    status: str = "Present"
    note: str = ""
