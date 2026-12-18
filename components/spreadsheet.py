from PyQt6.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QHBoxLayout, QPushButton, QFileDialog
from PyQt6.QtCore import pyqtSignal
import csv

class SpreadsheetTab(QWidget):
    changed = pyqtSignal()
    def __init__(self, data=None):
        super().__init__()
        data = data or {}
        layout = QVBoxLayout(self)
        bar = QHBoxLayout()
        add_row = QPushButton("+ Linha")
        add_col = QPushButton("+ Coluna")
        remove_row = QPushButton("− Linha")
        remove_col = QPushButton("− Coluna")
        export = QPushButton("Exportar CSV")
        for button in (add_row, add_col, remove_row, remove_col, export):
            bar.addWidget(button)
        layout.addLayout(bar)
        rows = data.get("rows", 12)
        cols = data.get("cols", 5)
        self.table = QTableWidget(rows, cols)
        self.table.setHorizontalHeaderLabels([f"Coluna {i+1}" for i in range(cols)])
        for r, row in enumerate(data.get("cells", [])):
            for c, value in enumerate(row[:cols]):
                self.table.setItem(r, c, QTableWidgetItem(str(value)))
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)
        add_row.clicked.connect(lambda: self.table.insertRow(self.table.rowCount()))
        add_col.clicked.connect(lambda: self.table.insertColumn(self.table.columnCount()))
        remove_row.clicked.connect(lambda: self.table.removeRow(self.table.currentRow()) if self.table.currentRow() >= 0 else None)
        remove_col.clicked.connect(lambda: self.table.removeColumn(self.table.currentColumn()) if self.table.currentColumn() >= 0 else None)
        export.clicked.connect(self.export_csv)
        self.table.itemChanged.connect(self.changed.emit)
        self.table.itemChanged.connect(lambda *_: None)
        for button in (add_row, add_col, remove_row, remove_col):
            button.clicked.connect(self.changed.emit)

    def export_csv(self):
        path, _ = QFileDialog.getSaveFileName(self, "Exportar planilha", "planilha.csv", "CSV (*.csv)")
        if path:
            with open(path, "w", newline="", encoding="utf-8-sig") as file:
                writer = csv.writer(file, delimiter=";")
                for r in range(self.table.rowCount()):
                    writer.writerow([
                        self.table.item(r, c).text() if self.table.item(r, c) else ""
                        for c in range(self.table.columnCount())
                    ])

    def to_dict(self):
        cells = []
        for r in range(self.table.rowCount()):
            cells.append([
                self.table.item(r, c).text() if self.table.item(r, c) else ""
                for c in range(self.table.columnCount())
            ])
        headers = [
            self.table.horizontalHeaderItem(c).text()
            if self.table.horizontalHeaderItem(c) else f"Coluna {c+1}"
            for c in range(self.table.columnCount())
        ]
        return {"type": "sheet", "rows": self.table.rowCount(), "cols": self.table.columnCount(),
                "cells": cells, "headers": headers}
