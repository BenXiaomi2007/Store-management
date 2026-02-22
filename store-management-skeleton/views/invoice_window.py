"""View class for sales invoice screen."""

from __future__ import annotations

try:
    from PyQt6 import uic
    from PyQt6.QtWidgets import QMainWindow
except Exception:
    uic = None
    QMainWindow = object


class InvoiceWindow(QMainWindow):
    """Sales invoice and checkout window."""

    def __init__(self) -> None:
        """Load invoice UI and initialize cart placeholders."""
        super().__init__()
        if uic is not None:
            try:
                uic.loadUi("ui/invoice_window.ui", self)
            except Exception:
                pass

    def bind_events(self) -> None:
        """Bind add-to-cart, checkout, and export actions."""
        pass

    def get_sale_input(self) -> dict:
        """Collect current sale inputs (product, quantity, customer)."""
        pass
