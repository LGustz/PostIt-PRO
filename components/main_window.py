from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QListWidget, QListWidgetItem, QMessageBox, QFrame
)
from PyQt6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self, manager):
        super().__init__()
        self.manager = manager
        self.setWindowTitle("PostIt Pro")
        self.resize(760, 520)
        self.setMinimumSize(620, 420)

        central = QWidget()
        self.setCentralWidget(central)
        outer = QVBoxLayout(central)
        outer.setContentsMargins(28, 24, 28, 24)
        outer.setSpacing(18)

        header = QHBoxLayout()
        brand = QVBoxLayout()
        title = QLabel("PostIt Pro")
        title.setObjectName("pageTitle")
        subtitle = QLabel("Suas ideias, organizadas na área de trabalho.")
        subtitle.setObjectName("muted")
        brand.addWidget(title)
        brand.addWidget(subtitle)
        header.addLayout(brand)
        header.addStretch()
        self.add_button = QPushButton("+  Nova janela")
        self.add_button.setObjectName("primary")
        self.add_button.clicked.connect(self.add_window)
        header.addWidget(self.add_button)
        outer.addLayout(header)

        summary = QFrame()
        summary.setObjectName("summary")
        summary_layout = QHBoxLayout(summary)
        summary_layout.setContentsMargins(18, 15, 18, 15)
        self.count_label = QLabel("0 de 7 janelas utilizadas")
        self.count_label.setObjectName("summaryText")
        summary_layout.addWidget(self.count_label)
        summary_layout.addStretch()
        outer.addWidget(summary)

        section = QLabel("JANELAS ATIVAS")
        section.setObjectName("sectionTitle")
        outer.addWidget(section)

        self.list = QListWidget()
        self.list.itemDoubleClicked.connect(self.open_selected)
        outer.addWidget(self.list, 1)

        footer = QHBoxLayout()
        hint = QLabel("Dica: dê dois cliques em uma janela para trazê-la à frente.")
        hint.setObjectName("muted")
        footer.addWidget(hint)
        footer.addStretch()
        outer.addLayout(footer)

        manager.changed.connect(self.refresh)
        self.refresh()

    def add_window(self):
        if self.manager.create_window() is None:
            QMessageBox.information(self, "Limite atingido", "Você pode manter até 7 janelas abertas.")
        self.refresh()

    def refresh(self):
        self.list.clear()
        active = [w for w in self.manager.windows if not w.is_closed]
        for window in active:
            item = QListWidgetItem(f"  {window.title_edit.text() or 'Sem título'}")
            item.setData(Qt.ItemDataRole.UserRole, window)
            self.list.addItem(item)
        self.count_label.setText(f"{len(active)} de 7 janelas utilizadas")
        self.add_button.setEnabled(len(active) < 7)

    def open_selected(self, item):
        window = item.data(Qt.ItemDataRole.UserRole)
        if window:
            window.showNormal()
            window.raise_()
            window.activateWindow()
