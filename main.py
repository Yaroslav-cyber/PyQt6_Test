import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QStackedLayout, QGridLayout, QLabel, QFormLayout, QLineEdit
)
from PyQt6.QtGui import QColor, QPalette
from PyQt6.QtCore import Qt


class Block(QWidget):
    def __init__(self, color):
        super().__init__()
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(color))
        self.setPalette(palette)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt6 App")
        self.resize(600, 450)

        main_layout = QVBoxLayout(self)

        # ========== HEADER ==========
        header = QHBoxLayout()
        header.addWidget(Block("#FF6B6B"))
        header.addWidget(Block("#6BCB77"))
        header.addWidget(Block("#4D96FF"))
        main_layout.addLayout(header)

        # ========== NAV BUTTONS ==========
        nav_buttons = QHBoxLayout()
        self.grid_btn = QPushButton("Grid page")
        self.form_btn = QPushButton("Form page")
        self.mixed_btn = QPushButton("Mixed page")

        for btn in (self.grid_btn, self.form_btn, self.mixed_btn):
            btn.setCheckable(True)

        nav_buttons.addWidget(self.grid_btn)
        nav_buttons.addWidget(self.form_btn)
        nav_buttons.addWidget(self.mixed_btn)
        main_layout.addLayout(nav_buttons)

        # ========== STACKED LAYOUT ==========
        self.stack = QStackedLayout()
        main_layout.addLayout(self.stack)

        # --- PAGE 1: GRID ---
        grid_page = QWidget()
        grid_layout = QGridLayout()
        for i in range(3):
            for j in range(3):
                cell = QLabel(f"Cell {i},{j}")
                cell.setAlignment(Qt.AlignmentFlag.AlignCenter)
                grid_layout.addWidget(cell, i, j)
        grid_page.setLayout(grid_layout)
        self.stack.addWidget(grid_page)

        # --- PAGE 2: FORM ---
        form_page = QWidget()
        form_layout = QFormLayout()
        form_layout.addRow("Name:", QLineEdit())
        form_layout.addRow("Email:", QLineEdit())
        form_layout.addRow("Phone:", QLineEdit())
        form_page.setLayout(form_layout)
        self.stack.addWidget(form_page)

        # --- PAGE 3: MIXED ---
        mixed_page = QWidget()
        mixed_main = QVBoxLayout()
        top_buttons = QHBoxLayout()
        top_buttons.addWidget(QPushButton("A"))
        top_buttons.addWidget(QPushButton("B"))
        mixed_main.addLayout(top_buttons)
        mixed_main.addWidget(QLabel("Mixed Layout Content"))
        mixed_page.setLayout(mixed_main)
        self.stack.addWidget(mixed_page)

        # Connect buttons
        self.grid_btn.clicked.connect(lambda: self.change_page(0, self.grid_btn))
        self.form_btn.clicked.connect(lambda: self.change_page(1, self.form_btn))
        self.mixed_btn.clicked.connect(lambda: self.change_page(2, self.mixed_btn))

        self.change_page(0, self.grid_btn)  # Default active

    def change_page(self, index, active_button):
        self.stack.setCurrentIndex(index)
        active_button.setChecked(True)
        for btn in (self.grid_btn, self.form_btn, self.mixed_btn):
            if btn != active_button:
                btn.setChecked(False)


if __name__ == '__main__':
    app = QApplication(sys.argv)

    # Load external stylesheet
    with open("style.qss", "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())

    window = MainWindow()
    window.show()
    sys.exit(app.exec())