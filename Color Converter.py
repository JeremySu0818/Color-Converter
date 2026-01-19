import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout,
    QHBoxLayout, QColorDialog
)
from PyQt5.QtGui import QColor, QPalette
from PyQt5.QtCore import Qt

# ✅ 深色 QSS 樣式
QSS_STYLE = """
QWidget {
    background-color: #2e2e2e;
    color: #f0f0f0;
    font-family: "Microsoft JhengHei";
    font-size: 14px;
}
QPushButton {
    background-color: #444;
    color: white;
    padding: 8px 16px;
    border-radius: 6px;
}
QPushButton:disabled {
    background-color: #222;
    color: #888;
}
QPushButton:hover:!disabled {
    background-color: #666;
}
QLineEdit {
    background-color: #1e1e1e;
    color: #f0f0f0;
    border: 1px solid #555;
    border-radius: 4px;
    padding: 4px;
}
QLabel {
    font-weight: bold;
}
QLabel#ColorPreview {
    border: 2px solid #888;
    border-radius: 6px;
}
"""

class ColorConverter(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("顏色代碼轉換器")
        self.setFixedSize(400, 300)
        self.setStyleSheet(QSS_STYLE)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        # HEX 輸入區
        hex_layout = QHBoxLayout()
        self.hex_input = QLineEdit()
        self.hex_input.setPlaceholderText("輸入 HEX（例如 #FF5733）")
        self.hex_input.textChanged.connect(self.hex_to_rgb)
        hex_layout.addWidget(QLabel("HEX:"))
        hex_layout.addWidget(self.hex_input)

        # RGB 輸入區
        rgb_layout = QHBoxLayout()
        self.r_input = QLineEdit()
        self.g_input = QLineEdit()
        self.b_input = QLineEdit()
        for box in (self.r_input, self.g_input, self.b_input):
            box.setFixedWidth(60)
            box.setMaxLength(3)
            box.setPlaceholderText("0-255")
            box.textChanged.connect(self.rgb_to_hex)

        rgb_layout.addWidget(QLabel("RGB:"))
        rgb_layout.addWidget(self.r_input)
        rgb_layout.addWidget(self.g_input)
        rgb_layout.addWidget(self.b_input)

        # 顏色顯示區
        self.color_preview = QLabel()
        self.color_preview.setObjectName("ColorPreview")
        self.color_preview.setFixedSize(120, 100)
        self.color_preview.setAutoFillBackground(True)
        self.update_color_preview(QColor("#FFFFFF"))

        # 選色器按鈕（加 emoji）
        pick_color_btn = QPushButton("🎨 選擇顏色")
        pick_color_btn.clicked.connect(self.pick_color)

        # 加入 layout
        layout.addLayout(hex_layout)
        layout.addLayout(rgb_layout)
        layout.addWidget(self.color_preview, alignment=Qt.AlignCenter)
        layout.addWidget(pick_color_btn, alignment=Qt.AlignCenter)

        self.setLayout(layout)

    def hex_to_rgb(self):
        hex_code = self.hex_input.text().strip().lstrip('#')
        if len(hex_code) == 6:
            try:
                r = int(hex_code[0:2], 16)
                g = int(hex_code[2:4], 16)
                b = int(hex_code[4:6], 16)
                self.r_input.setText(str(r))
                self.g_input.setText(str(g))
                self.b_input.setText(str(b))
                self.update_color_preview(QColor(f"#{hex_code}"))
            except ValueError:
                pass

    def rgb_to_hex(self):
        try:
            r = int(self.r_input.text())
            g = int(self.g_input.text())
            b = int(self.b_input.text())
            if 0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255:
                hex_code = f"#{r:02X}{g:02X}{b:02X}"
                self.hex_input.setText(hex_code)
                self.update_color_preview(QColor(r, g, b))
        except ValueError:
            pass

    def update_color_preview(self, color: QColor):
        # ✅ 用 setStyleSheet 取代 palette（保證所有主題有效）
        hex_code = color.name()
        self.color_preview.setText("")
        self.color_preview.setStyleSheet(f"""
            background-color: {hex_code};
            border: 2px solid #888;
            border-radius: 6px;
        """)

    def pick_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.hex_input.setText(color.name())
            self.hex_to_rgb()


if __name__ == "__main__":
    from PyQt5.QtCore import QCoreApplication
    QCoreApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
    QCoreApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)

    app = QApplication(sys.argv)
    window = ColorConverter()
    window.show()
    sys.exit(app.exec_())
