import sys
from PyQt6.QtWidgets import QApplication
from core.storage import Storage
from core.window_manager import WindowManager
from components.main_window import MainWindow
from features.themes import apply_theme

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("PostIt Pro")
    apply_theme(app)
    storage = Storage()
    manager = WindowManager(storage)
    window = MainWindow(manager)
    window.show()
    manager.restore_windows()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
