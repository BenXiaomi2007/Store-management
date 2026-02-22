"""Application entry point for the mini-store management system."""

from __future__ import annotations

import sys

try:
    from PyQt6.QtWidgets import QApplication
    from views.login_window import LoginWindow
except Exception:
    QApplication = None
    LoginWindow = None


def main() -> int:
    """Bootstrap the application and show the login window.

    Returns:
        int: Process exit code.
    """
    if QApplication is None or LoginWindow is None:
        print("PyQt6 or project modules are not ready yet. Install requirements and implement views.")
        return 0

    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
