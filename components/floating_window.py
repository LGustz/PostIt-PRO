from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit,
    QTabWidget, QColorDialog, QMessageBox
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QColor
from components.spreadsheet import SpreadsheetTab
from components.note_editor import NoteEditor


class FloatingWindow(QWidget):
    def __init__(self, data, manager):
        super().__init__()
        self.manager = manager
        self.data = data
        self.is_closed = False

        flags = Qt.WindowType.Window
        if data.get("always_on_top", True):
            flags |= Qt.WindowType.WindowStaysOnTopHint
        self.setWindowFlags(flags)

        self.resize(data.get("width", 380), data.get("height", 350))
        self.move(data.get("x", 150), data.get("y", 150))
        self.setMinimumSize(290, 230)
        self.setWindowTitle("PostIt Pro")

        root = QVBoxLayout(self)
        root.setContentsMargins(12, 12, 12, 12)
        root.setSpacing(10)

        top = QHBoxLayout()
        self.title_edit = QLineEdit(data.get("title", "Nova nota"))
        self.title_edit.setPlaceholderText("Nome da janela")
        self.title_edit.setClearButtonEnabled(True)
        self.title_edit.textChanged.connect(self.persist)
        top.addWidget(self.title_edit, 1)

        self.pin_button = QPushButton("Fixar")
        self.pin_button.setCheckable(True)
        self.pin_button.setChecked(data.get("always_on_top", True))
        self.pin_button.setToolTip("Manter esta janela sobre as demais")
        self.pin_button.clicked.connect(self.toggle_top)
        top.addWidget(self.pin_button)

        minimize = QPushButton("—")
        minimize.setFixedWidth(34)
        minimize.setToolTip("Minimizar")
        minimize.clicked.connect(self.showMinimized)
        top.addWidget(minimize)

        close = QPushButton("×")
        close.setFixedWidth(34)
        close.setToolTip("Fechar janela")
        close.clicked.connect(self.close)
        top.addWidget(close)
        root.addLayout(top)

        self.tabs = QTabWidget()
        self.tabs.setMovable(True)
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.remove_tab)
        root.addWidget(self.tabs, 1)

        actions = QHBoxLayout()
        add_note = QPushButton("+ Anotação")
        add_note.clicked.connect(lambda: self.add_tab("note"))
        add_sheet = QPushButton("+ Planilha")
        add_sheet.clicked.connect(lambda: self.add_tab("sheet"))
        actions.addWidget(add_note)
        actions.addWidget(add_sheet)
        actions.addStretch()
        root.addLayout(actions)

        for tab in data.get("tabs", []):
            self.add_tab(tab.get("type", "note"), tab)
        if self.tabs.count() == 0:
            self.add_tab("note")

        self.tabs.setCurrentIndex(min(data.get("active_tab", 0), self.tabs.count() - 1))
        self.tabs.currentChanged.connect(self.persist)
        self.tabs.tabBar().tabMoved.connect(self.persist)
        self.apply_window_style()

    def apply_window_style(self):
        self.setStyleSheet("""
            QWidget {
                background: #ffffff;
                color: #111111;
            }
            QLineEdit {
                background: #ffffff;
                color: #111111;
                border: 1px solid #d0d0d0;
                border-radius: 7px;
                padding: 7px 9px;
                font-weight: 600;
            }
            QPushButton {
                background: #ffffff;
                color: #111111;
                border: 1px solid #c9c9c9;
                border-radius: 7px;
                padding: 7px 10px;
            }
            QPushButton:hover {
                background: #eeeeee;
            }
            QPushButton:checked {
                background: #111111;
                color: #ffffff;
                border-color: #111111;
            }
            QTabWidget::pane {
                border: 1px solid #d7d7d7;
                border-radius: 7px;
                background: #ffffff;
            }
            QTabBar::tab {
                background: #eeeeee;
                color: #333333;
                border: 1px solid #d7d7d7;
                padding: 7px 11px;
                margin-right: 3px;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
            }
            QTabBar::tab:selected {
                background: #ffffff;
                color: #000000;
                font-weight: 600;
            }
        """)

    def add_tab(self, kind, data=None):
        data = data or {
            "title": "Anotação" if kind == "note" else "Planilha"
        }
        widget = SpreadsheetTab(data) if kind == "sheet" else NoteEditor(data)
        index = self.tabs.addTab(widget, data.get("title", "Anotação"))
        self.tabs.setCurrentIndex(index)
        widget.changed.connect(self.persist)
        self.persist()

    def remove_tab(self, index):
        if self.tabs.count() <= 1:
            QMessageBox.information(
                self, "Ação não permitida",
                "Cada janela precisa ter pelo menos uma aba."
            )
            return
        widget = self.tabs.widget(index)
        self.tabs.removeTab(index)
        widget.deleteLater()
        self.persist()

    def toggle_top(self):
        self.data["always_on_top"] = self.pin_button.isChecked()
        geometry = self.geometry()
        self.setWindowFlag(
            Qt.WindowType.WindowStaysOnTopHint,
            self.data["always_on_top"]
        )
        self.setGeometry(geometry)
        self.show()
        self.persist()

    def to_dict(self):
        tabs = []
        for index in range(self.tabs.count()):
            widget = self.tabs.widget(index)
            item = widget.to_dict()
            item["title"] = self.tabs.tabText(index)
            tabs.append(item)

        return {
            "title": self.title_edit.text(),
            "x": self.x(),
            "y": self.y(),
            "width": self.width(),
            "height": self.height(),
            "always_on_top": self.data.get("always_on_top", True),
            "background": "#ffffff",
            "text_color": "#111111",
            "tabs": tabs,
            "active_tab": self.tabs.currentIndex()
        }

    def persist(self, *_):
        if not self.is_closed:
            self.manager.save()
            self.manager.changed.emit()

    def moveEvent(self, event):
        super().moveEvent(event)
        self.persist()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.persist()

    def closeEvent(self, event):
        self.is_closed = True
        self.manager.save()
        self.manager.changed.emit()
        event.accept()
