def apply_theme(app):
    app.setStyle("Fusion")
    app.setStyleSheet("""
        * {
            font-family: "Segoe UI";
            color: #111111;
        }
        QWidget {
            background: #ffffff;
            font-size: 10pt;
        }
        QMainWindow {
            background: #f4f4f4;
        }
        QLabel#pageTitle {
            font-size: 25pt;
            font-weight: 700;
            color: #000000;
        }
        QLabel#muted {
            color: #666666;
        }
        QLabel#sectionTitle {
            color: #555555;
            font-size: 9pt;
            font-weight: 700;
            letter-spacing: 1px;
        }
        QFrame#summary {
            background: #ffffff;
            border: 1px solid #dedede;
            border-radius: 12px;
        }
        QLabel#summaryText {
            color: #111111;
            font-size: 11pt;
            font-weight: 600;
        }
        QListWidget {
            background: #ffffff;
            border: 1px solid #dedede;
            border-radius: 12px;
            padding: 8px;
            outline: none;
        }
        QListWidget::item {
            color: #111111;
            padding: 14px;
            border-radius: 7px;
        }
        QListWidget::item:hover {
            background: #f0f0f0;
        }
        QListWidget::item:selected {
            background: #e5e5e5;
            color: #000000;
        }
        QPushButton {
            background: #ffffff;
            color: #111111;
            border: 1px solid #cfcfcf;
            border-radius: 8px;
            padding: 9px 13px;
        }
        QPushButton:hover {
            background: #eeeeee;
            border-color: #888888;
        }
        QPushButton:pressed {
            background: #dddddd;
        }
        QPushButton:disabled {
            color: #999999;
            background: #f3f3f3;
        }
        QPushButton#primary {
            background: #111111;
            color: #ffffff;
            border: 1px solid #111111;
            font-weight: 600;
            padding: 11px 17px;
        }
        QPushButton#primary:hover {
            background: #333333;
        }
        QTabWidget::pane {
            border: 1px solid #d7d7d7;
            border-radius: 7px;
            background: #ffffff;
            top: -1px;
        }
        QTabBar::tab {
            background: #eeeeee;
            color: #333333;
            border: 1px solid #d7d7d7;
            padding: 8px 13px;
            margin-right: 3px;
            border-top-left-radius: 6px;
            border-top-right-radius: 6px;
        }
        QTabBar::tab:selected {
            background: #ffffff;
            color: #000000;
            border-bottom-color: #ffffff;
            font-weight: 600;
        }
        QLineEdit, QSpinBox, QComboBox {
            background: #ffffff;
            color: #111111;
            border: 1px solid #cccccc;
            border-radius: 6px;
            padding: 6px;
            selection-background-color: #333333;
            selection-color: #ffffff;
        }
        QTextEdit, QPlainTextEdit, QTableWidget {
            background: #ffffff;
            color: #111111;
            border: 1px solid #d5d5d5;
            gridline-color: #e2e2e2;
            selection-background-color: #333333;
            selection-color: #ffffff;
        }
        QHeaderView::section {
            background: #eeeeee;
            color: #111111;
            border: 0;
            border-right: 1px solid #d5d5d5;
            border-bottom: 1px solid #d5d5d5;
            padding: 6px;
            font-weight: 600;
        }
        QToolBar {
            background: #ffffff;
            border: 0;
            spacing: 5px;
        }
        QScrollBar:vertical {
            background: #f2f2f2;
            width: 10px;
            margin: 0;
        }
        QScrollBar::handle:vertical {
            background: #bdbdbd;
            min-height: 25px;
            border-radius: 5px;
        }
        QScrollBar::handle:vertical:hover {
            background: #888888;
        }
    """)
