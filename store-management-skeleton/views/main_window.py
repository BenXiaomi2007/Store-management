"""View class for the main dashboard/navigation window."""

from __future__ import annotations

try:
    from PyQt6 import uic
    from PyQt6.QtWidgets import QMainWindow
except Exception:
    uic = None
    QMainWindow = object


class MainWindow(QMainWindow):
    """Application main window after successful login."""

    def __init__(self) -> None:
        """Load main UI and initialize navigation placeholders."""
        super().__init__()
        if uic is not None:
            try:
                uic.loadUi("ui/main_window.ui", self)
            except Exception:
                pass

    def bind_events(self) -> None:
        """Bind navigation buttons to open feature windows."""
        pass
