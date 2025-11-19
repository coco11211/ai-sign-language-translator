"""
About Dialog
Application information and credits
"""

from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from ..utils.helpers import get_app_version


class AboutDialog(QDialog):
    """About dialog showing application information"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("About AI Sign Language Translator")
        self.setFixedSize(500, 400)
        self.setModal(True)

        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)

        # App icon/logo (placeholder)
        logo_label = QLabel("🤟")
        logo_label.setFont(QFont('Segoe UI Emoji', 72))
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(logo_label)

        # App name
        name_label = QLabel("AI Sign Language Translator")
        name_label.setFont(QFont('Segoe UI', 18, QFont.Weight.Bold))
        name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(name_label)

        # Version
        version_label = QLabel(f"Version {get_app_version()}")
        version_label.setFont(QFont('Segoe UI', 11))
        version_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        version_label.setStyleSheet("color: #666666;")
        layout.addWidget(version_label)

        # Description
        description = QLabel(
            "Production-ready AI-powered sign language translation\n"
            "application for Windows 11.\n\n"
            "Real-time hand detection and gesture recognition\n"
            "using advanced computer vision and machine learning."
        )
        description.setFont(QFont('Segoe UI', 10))
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)
        description.setWordWrap(True)
        description.setStyleSheet("color: #333333;")
        layout.addWidget(description)

        # Technology stack
        tech_label = QLabel(
            "Built with: Python • PyQt6 • MediaPipe • TensorFlow • OpenCV"
        )
        tech_label.setFont(QFont('Segoe UI', 9))
        tech_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        tech_label.setStyleSheet("color: #0078d4;")
        layout.addWidget(tech_label)

        layout.addStretch()

        # Copyright
        copyright_label = QLabel("© 2024 AI Sign Language Team")
        copyright_label.setFont(QFont('Segoe UI', 9))
        copyright_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        copyright_label.setStyleSheet("color: #999999;")
        layout.addWidget(copyright_label)

        # Close button
        button_layout = QHBoxLayout()
        button_layout.addStretch()

        close_button = QPushButton("Close")
        close_button.setMinimumWidth(100)
        close_button.clicked.connect(self.accept)
        button_layout.addWidget(close_button)

        button_layout.addStretch()
        layout.addLayout(button_layout)

        self.setLayout(layout)

        # Apply styling
        self.setStyleSheet("""
            QDialog {
                background-color: white;
            }
        """)
