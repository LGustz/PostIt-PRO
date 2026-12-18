from PyQt6.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QToolBar, QColorDialog, QFontComboBox, QSpinBox, QPushButton
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtGui import QColor, QTextCharFormat, QTextCursor, QAction

class NoteEditor(QWidget):
    changed = pyqtSignal()
    def __init__(self, data=None):
        super().__init__()
        data = data or {}
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)
        toolbar = QToolBar()
        self.fonts = QFontComboBox()
        toolbar.addWidget(self.fonts)
        self.size = QSpinBox()
        self.size.setRange(7, 48)
        self.size.setValue(11)
        toolbar.addWidget(self.size)
        bold = QAction("B", self)
        bold.triggered.connect(lambda: self.editor.setFontWeight(700 if self.editor.fontWeight() < 700 else 400))
        toolbar.addAction(bold)
        color = QAction("Cor", self)
        color.triggered.connect(self.choose_text_color)
        toolbar.addAction(color)
        layout.addWidget(toolbar)
        self.editor = QTextEdit()
        self.editor.setAcceptRichText(True)
        self.editor.setHtml(data.get("content", ""))
        layout.addWidget(self.editor)
        self.fonts.currentFontChanged.connect(self.set_font)
        self.size.valueChanged.connect(self.set_size)
        self.editor.textChanged.connect(self.changed.emit)

    def set_font(self, font):
        self.editor.setCurrentFont(font)
    def set_size(self, size):
        self.editor.setFontPointSize(size)
    def choose_text_color(self):
        color = QColorDialog.getColor(self.editor.textColor(), self)
        if color.isValid():
            self.editor.setTextColor(color)
    def to_dict(self):
        return {"type": "note", "content": self.editor.toHtml()}
