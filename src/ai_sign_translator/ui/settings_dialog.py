"""
Settings Dialog
Configuration interface for the application
"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QTabWidget, QWidget,
    QLabel, QSpinBox, QDoubleSpinBox, QComboBox, QCheckBox,
    QPushButton, QGroupBox, QFormLayout, QLineEdit, QFileDialog
)
from PyQt6.QtCore import Qt
from loguru import logger

from ..utils.config import Config


class SettingsDialog(QDialog):
    """Settings configuration dialog"""

    def __init__(self, config: Config, parent=None):
        super().__init__(parent)
        self.config = config
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Settings")
        self.setMinimumSize(600, 500)
        self.setModal(True)

        layout = QVBoxLayout()
        layout.setSpacing(15)

        # Create tab widget
        tabs = QTabWidget()

        # Add tabs
        tabs.addTab(self.create_video_tab(), "Video")
        tabs.addTab(self.create_detection_tab(), "Detection")
        tabs.addTab(self.create_recognition_tab(), "Recognition")
        tabs.addTab(self.create_translation_tab(), "Translation")
        tabs.addTab(self.create_advanced_tab(), "Advanced")

        layout.addWidget(tabs)

        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()

        reset_button = QPushButton("Reset to Defaults")
        reset_button.clicked.connect(self.reset_defaults)
        button_layout.addWidget(reset_button)

        cancel_button = QPushButton("Cancel")
        cancel_button.clicked.connect(self.reject)
        button_layout.addWidget(cancel_button)

        save_button = QPushButton("Save")
        save_button.clicked.connect(self.save_settings)
        save_button.setDefault(True)
        button_layout.addWidget(save_button)

        layout.addLayout(button_layout)

        self.setLayout(layout)

        # Apply styling
        self.setStyleSheet("""
            QDialog {
                background-color: #f3f3f3;
            }
            QTabWidget::pane {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                background-color: white;
            }
            QTabBar::tab {
                background-color: #e0e0e0;
                padding: 10px 20px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background-color: white;
            }
        """)

    def create_video_tab(self) -> QWidget:
        """Create video settings tab"""
        widget = QWidget()
        layout = QVBoxLayout()

        group = QGroupBox("Video Settings")
        form = QFormLayout()

        # Camera index
        self.camera_index = QSpinBox()
        self.camera_index.setMinimum(0)
        self.camera_index.setMaximum(10)
        self.camera_index.setValue(self.config.get('video.camera_index', 0))
        form.addRow("Camera Index:", self.camera_index)

        # Resolution width
        self.res_width = QSpinBox()
        self.res_width.setMinimum(320)
        self.res_width.setMaximum(3840)
        self.res_width.setSingleStep(160)
        self.res_width.setValue(self.config.get('video.resolution.width', 1280))
        form.addRow("Resolution Width:", self.res_width)

        # Resolution height
        self.res_height = QSpinBox()
        self.res_height.setMinimum(240)
        self.res_height.setMaximum(2160)
        self.res_height.setSingleStep(120)
        self.res_height.setValue(self.config.get('video.resolution.height', 720))
        form.addRow("Resolution Height:", self.res_height)

        # FPS
        self.fps = QSpinBox()
        self.fps.setMinimum(15)
        self.fps.setMaximum(60)
        self.fps.setValue(self.config.get('video.fps', 30))
        form.addRow("FPS:", self.fps)

        # Mirror
        self.mirror = QCheckBox()
        self.mirror.setChecked(self.config.get('video.mirror', True))
        form.addRow("Mirror Video:", self.mirror)

        group.setLayout(form)
        layout.addWidget(group)
        layout.addStretch()

        widget.setLayout(layout)
        return widget

    def create_detection_tab(self) -> QWidget:
        """Create hand detection settings tab"""
        widget = QWidget()
        layout = QVBoxLayout()

        group = QGroupBox("Hand Detection Settings")
        form = QFormLayout()

        # Max hands
        self.max_hands = QSpinBox()
        self.max_hands.setMinimum(1)
        self.max_hands.setMaximum(4)
        self.max_hands.setValue(self.config.get('detection.max_hands', 2))
        form.addRow("Maximum Hands:", self.max_hands)

        # Detection confidence
        self.detection_confidence = QDoubleSpinBox()
        self.detection_confidence.setMinimum(0.1)
        self.detection_confidence.setMaximum(1.0)
        self.detection_confidence.setSingleStep(0.05)
        self.detection_confidence.setValue(
            self.config.get('detection.min_detection_confidence', 0.7)
        )
        form.addRow("Min Detection Confidence:", self.detection_confidence)

        # Tracking confidence
        self.tracking_confidence = QDoubleSpinBox()
        self.tracking_confidence.setMinimum(0.1)
        self.tracking_confidence.setMaximum(1.0)
        self.tracking_confidence.setSingleStep(0.05)
        self.tracking_confidence.setValue(
            self.config.get('detection.min_tracking_confidence', 0.5)
        )
        form.addRow("Min Tracking Confidence:", self.tracking_confidence)

        group.setLayout(form)
        layout.addWidget(group)
        layout.addStretch()

        widget.setLayout(layout)
        return widget

    def create_recognition_tab(self) -> QWidget:
        """Create gesture recognition settings tab"""
        widget = QWidget()
        layout = QVBoxLayout()

        group = QGroupBox("Gesture Recognition Settings")
        form = QFormLayout()

        # Confidence threshold
        self.recognition_confidence = QDoubleSpinBox()
        self.recognition_confidence.setMinimum(0.1)
        self.recognition_confidence.setMaximum(1.0)
        self.recognition_confidence.setSingleStep(0.05)
        self.recognition_confidence.setValue(
            self.config.get('recognition.confidence_threshold', 0.7)
        )
        form.addRow("Confidence Threshold:", self.recognition_confidence)

        # Enable ML model
        self.enable_ml = QCheckBox()
        self.enable_ml.setChecked(self.config.get('recognition.enable_ml_model', False))
        form.addRow("Enable ML Model:", self.enable_ml)

        # Model path
        model_layout = QHBoxLayout()
        self.model_path = QLineEdit()
        self.model_path.setText(self.config.get('recognition.model_path', ''))
        model_layout.addWidget(self.model_path)

        browse_button = QPushButton("Browse...")
        browse_button.clicked.connect(self.browse_model)
        model_layout.addWidget(browse_button)

        form.addRow("Model Path:", model_layout)

        group.setLayout(form)
        layout.addWidget(group)
        layout.addStretch()

        widget.setLayout(layout)
        return widget

    def create_translation_tab(self) -> QWidget:
        """Create translation settings tab"""
        widget = QWidget()
        layout = QVBoxLayout()

        group = QGroupBox("Translation Settings")
        form = QFormLayout()

        # Sign language
        self.sign_language = QComboBox()
        self.sign_language.addItems(['ASL', 'BSL', 'FSL', 'GSL', 'JSL'])
        current_lang = self.config.get('translation.sign_language', 'ASL')
        index = self.sign_language.findText(current_lang)
        if index >= 0:
            self.sign_language.setCurrentIndex(index)
        form.addRow("Sign Language:", self.sign_language)

        # Word timeout
        self.word_timeout = QDoubleSpinBox()
        self.word_timeout.setMinimum(0.5)
        self.word_timeout.setMaximum(10.0)
        self.word_timeout.setSingleStep(0.5)
        self.word_timeout.setValue(self.config.get('translation.word_timeout', 2.0))
        self.word_timeout.setSuffix(" seconds")
        form.addRow("Word Timeout:", self.word_timeout)

        # Sentence timeout
        self.sentence_timeout = QDoubleSpinBox()
        self.sentence_timeout.setMinimum(1.0)
        self.sentence_timeout.setMaximum(20.0)
        self.sentence_timeout.setSingleStep(1.0)
        self.sentence_timeout.setValue(self.config.get('translation.sentence_timeout', 5.0))
        self.sentence_timeout.setSuffix(" seconds")
        form.addRow("Sentence Timeout:", self.sentence_timeout)

        group.setLayout(form)
        layout.addWidget(group)
        layout.addStretch()

        widget.setLayout(layout)
        return widget

    def create_advanced_tab(self) -> QWidget:
        """Create advanced settings tab"""
        widget = QWidget()
        layout = QVBoxLayout()

        group = QGroupBox("Advanced Settings")
        form = QFormLayout()

        # Enable logging
        self.enable_logging = QCheckBox()
        self.enable_logging.setChecked(self.config.get('advanced.enable_logging', True))
        form.addRow("Enable Logging:", self.enable_logging)

        # Log level
        self.log_level = QComboBox()
        self.log_level.addItems(['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'])
        current_level = self.config.get('advanced.log_level', 'INFO')
        index = self.log_level.findText(current_level)
        if index >= 0:
            self.log_level.setCurrentIndex(index)
        form.addRow("Log Level:", self.log_level)

        # Save screenshots
        self.save_screenshots = QCheckBox()
        self.save_screenshots.setChecked(self.config.get('advanced.save_screenshots', False))
        form.addRow("Save Screenshots:", self.save_screenshots)

        group.setLayout(form)
        layout.addWidget(group)
        layout.addStretch()

        widget.setLayout(layout)
        return widget

    def browse_model(self):
        """Browse for model file"""
        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Select Model File",
            "",
            "Model Files (*.pkl *.h5 *.pb);;All Files (*)"
        )
        if filename:
            self.model_path.setText(filename)

    def save_settings(self):
        """Save settings to configuration"""
        # Video settings
        self.config.set('video.camera_index', self.camera_index.value())
        self.config.set('video.resolution.width', self.res_width.value())
        self.config.set('video.resolution.height', self.res_height.value())
        self.config.set('video.fps', self.fps.value())
        self.config.set('video.mirror', self.mirror.isChecked())

        # Detection settings
        self.config.set('detection.max_hands', self.max_hands.value())
        self.config.set('detection.min_detection_confidence', self.detection_confidence.value())
        self.config.set('detection.min_tracking_confidence', self.tracking_confidence.value())

        # Recognition settings
        self.config.set('recognition.confidence_threshold', self.recognition_confidence.value())
        self.config.set('recognition.enable_ml_model', self.enable_ml.isChecked())
        self.config.set('recognition.model_path', self.model_path.text())

        # Translation settings
        self.config.set('translation.sign_language', self.sign_language.currentText())
        self.config.set('translation.word_timeout', self.word_timeout.value())
        self.config.set('translation.sentence_timeout', self.sentence_timeout.value())

        # Advanced settings
        self.config.set('advanced.enable_logging', self.enable_logging.isChecked())
        self.config.set('advanced.log_level', self.log_level.currentText())
        self.config.set('advanced.save_screenshots', self.save_screenshots.isChecked())

        # Save configuration
        if self.config.save():
            logger.info("Settings saved successfully")
            self.accept()
        else:
            logger.error("Failed to save settings")

    def reset_defaults(self):
        """Reset all settings to defaults"""
        from PyQt6.QtWidgets import QMessageBox

        reply = QMessageBox.question(
            self,
            "Reset Settings",
            "Are you sure you want to reset all settings to defaults?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.config.reset_to_defaults()
            self.accept()
