from PyQt6.QtCore import QObject, pyqtSignal
from components.floating_window import FloatingWindow

MAX_WINDOWS = 7

class WindowManager(QObject):
    changed = pyqtSignal()

    def __init__(self, storage):
        super().__init__()
        self.storage = storage
        self.windows = []
        self.data = storage.load()

    def create_window(self, window_data=None):
        self._remove_closed()
        if len(self.windows) >= MAX_WINDOWS:
            return None
        item = window_data or {
            "title": f"Nota {len(self.windows) + 1}",
            "x": 160 + len(self.windows) * 35,
            "y": 140 + len(self.windows) * 35,
            "width": 360, "height": 330,
            "always_on_top": True, "background": "#ffffff",
            "text_color": "#111111",
            "tabs": [{"title": "Anotação", "type": "note", "content": ""}],
            "active_tab": 0
        }
        window = FloatingWindow(item, self)
        self.windows.append(window)
        window.show()
        self.changed.emit()
        return window

    def _remove_closed(self):
        self.windows = [w for w in self.windows if not w.is_closed]

    def serialize(self):
        self._remove_closed()
        return {"version": 1, "windows": [w.to_dict() for w in self.windows]}

    def save(self):
        self.storage.save(self.serialize())

    def restore_windows(self):
        saved = self.data.get("windows", [])
        for item in saved[:MAX_WINDOWS]:
            self.create_window(item)

    def close_all(self):
        for window in list(self.windows):
            window.close()
        self.save()
