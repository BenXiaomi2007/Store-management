"""View class for product management screen."""

from __future__ import annotations

try:
    from PyQt6 import uic
    from PyQt6.QtWidgets import QMainWindow
except Exception:
    uic = None
    QMainWindow = object


class ProductWindow(QMainWindow):
    """Product management window."""

    def __init__(self) -> None:
        """Load product UI and prepare widgets for controller binding."""
        super().__init__()
        if uic is not None:
            try:
                uic.loadUi("ui/product_window.ui", self)
            except Exception:
                pass

    def bind_events(self) -> None:
        """Bind product CRUD/search buttons (placeholder)."""
        pass

    def get_form_data(self) -> dict:
        """Collect product form inputs from UI widgets."""
        pass
