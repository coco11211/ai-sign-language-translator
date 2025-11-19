"""
Main Window UI
Modern Windows 11 interface for the AI Sign Language Translator
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QLabel, QTextEdit, QGroupBox, QStatusBar, QMenuBar, QMenu,
    QSplitter, QFrame
)
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QThread
from PyQt6.QtGui import QImage, QPixmap, QAction, QFont, QIcon
import cv2
import numpy as np
from loguru import logger

from ..core.hand_detector import HandDetector
from ..core.gesture_recognizer import GestureRecognizer
from ..core.translator import SignLanguageTranslator
from ..core.video_processor import VideoProcessor
from ..utils.config import Config


class VideoThread(QThread):
    """Thread for video processing"""
    frame_ready = pyqtSignal(np.ndarray)

    def __init__(self, video_processor, hand_detector):
        super().__init__()
        self.video_processor = video_processor
        self.hand_detector = hand_detector
        self.running = True

    def run(self):
        """Process video frames"""
        while self.running:
            ret, frame = self.video_processor.read_frame()
            if ret and frame is not None:
                self.frame_ready.emit(frame)
            self.msleep(33)  # ~30 FPS

    def stop(self):
        """Stop the thread"""
        self.running = False


class MainWindow(QMainWindow):
    """Main application window with Windows 11 modern design"""

    def __init__(self, config: Config):
        super().__init__()
        self.config = config

        # Initialize AI components
        self.hand_detector = None
        self.gesture_recognizer = None
        self.translator = None
        self.video_processor = None
        self.video_thread = None

        # UI state
        self.is_running = False
        self.current_frame = None
        self.fps_counter = 0
        self.fps_value = 0

        # Initialize UI
        self.init_ui()
        self.init_components()
        self.setup_timers()

        logger.info("MainWindow initialized")

    def init_ui(self):
        """Initialize the user interface"""
        # Window properties
        self.setWindowTitle(self.config.get('app.name', 'AI Sign Language Translator'))
        self.setGeometry(100, 100,
                        self.config.get('ui.window_width', 1400),
                        self.config.get('ui.window_height', 900))

        # Apply Windows 11 style
        self.apply_windows11_style()

        # Create menu bar
        self.create_menu_bar()

        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        main_layout = QHBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(15, 15, 15, 15)

        # Create splitter for resizable panels
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left panel - Video feed
        left_panel = self.create_video_panel()
        splitter.addWidget(left_panel)

        # Right panel - Translation output
        right_panel = self.create_translation_panel()
        splitter.addWidget(right_panel)

        # Set splitter sizes (60% video, 40% translation)
        splitter.setSizes([840, 560])

        main_layout.addWidget(splitter)

        # Create status bar
        self.create_status_bar()

    def apply_windows11_style(self):
        """Apply modern Windows 11 styling"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f3f3f3;
            }
            QGroupBox {
                font-size: 14px;
                font-weight: bold;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                margin-top: 12px;
                padding-top: 10px;
                background-color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 5px;
            }
            QPushButton {
                background-color: #0078d4;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 13px;
                font-weight: bold;
                min-width: 100px;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
            QPushButton:disabled {
                background-color: #cccccc;
                color: #666666;
            }
            QLabel {
                font-size: 12px;
                color: #333333;
            }
            QTextEdit {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                padding: 10px;
                font-size: 16px;
                font-family: 'Segoe UI', sans-serif;
                background-color: white;
            }
            QStatusBar {
                background-color: #f9f9f9;
                border-top: 1px solid #e0e0e0;
            }
            QMenuBar {
                background-color: white;
                border-bottom: 1px solid #e0e0e0;
                padding: 5px;
            }
            QMenuBar::item {
                padding: 8px 15px;
                background-color: transparent;
            }
            QMenuBar::item:selected {
                background-color: #e5f3ff;
                border-radius: 4px;
            }
            QMenu {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 6px;
            }
            QMenu::item {
                padding: 8px 30px;
            }
            QMenu::item:selected {
                background-color: #e5f3ff;
            }
        """)

    def create_menu_bar(self):
        """Create application menu bar"""
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu('&File')

        export_action = QAction('&Export Translation...', self)
        export_action.triggered.connect(self.export_translation)
        file_menu.addAction(export_action)

        file_menu.addSeparator()

        exit_action = QAction('E&xit', self)
        exit_action.setShortcut('Ctrl+Q')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # View menu
        view_menu = menubar.addMenu('&View')

        self.toggle_landmarks_action = QAction('Show &Landmarks', self, checkable=True)
        self.toggle_landmarks_action.setChecked(self.config.get('ui.show_landmarks', True))
        view_menu.addAction(self.toggle_landmarks_action)

        self.toggle_fps_action = QAction('Show &FPS', self, checkable=True)
        self.toggle_fps_action.setChecked(self.config.get('ui.show_fps', True))
        view_menu.addAction(self.toggle_fps_action)

        # Settings menu
        settings_menu = menubar.addMenu('&Settings')

        preferences_action = QAction('&Preferences...', self)
        preferences_action.triggered.connect(self.show_settings)
        settings_menu.addAction(preferences_action)

        # Help menu
        help_menu = menubar.addMenu('&Help')

        about_action = QAction('&About', self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

        help_action = QAction('&User Guide', self)
        help_action.triggered.connect(self.show_help)
        help_menu.addAction(help_action)

    def create_video_panel(self) -> QGroupBox:
        """Create video feed panel"""
        panel = QGroupBox("Live Video Feed")

        layout = QVBoxLayout()
        layout.setSpacing(10)

        # Video display label
        self.video_label = QLabel()
        self.video_label.setMinimumSize(640, 480)
        self.video_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.video_label.setStyleSheet("""
            QLabel {
                background-color: #1a1a1a;
                border-radius: 8px;
                border: 2px solid #e0e0e0;
            }
        """)
        self.video_label.setText("Camera feed will appear here")
        layout.addWidget(self.video_label)

        # Control buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

        self.start_button = QPushButton("▶ Start Camera")
        self.start_button.clicked.connect(self.start_camera)
        button_layout.addWidget(self.start_button)

        self.stop_button = QPushButton("⏹ Stop Camera")
        self.stop_button.clicked.connect(self.stop_camera)
        self.stop_button.setEnabled(False)
        button_layout.addWidget(self.stop_button)

        self.snapshot_button = QPushButton("📷 Snapshot")
        self.snapshot_button.clicked.connect(self.take_snapshot)
        self.snapshot_button.setEnabled(False)
        button_layout.addWidget(self.snapshot_button)

        button_layout.addStretch()
        layout.addLayout(button_layout)

        # Info panel
        info_layout = QHBoxLayout()
        info_layout.setSpacing(20)

        self.gesture_label = QLabel("Gesture: None")
        self.gesture_label.setFont(QFont('Segoe UI', 12, QFont.Weight.Bold))
        info_layout.addWidget(self.gesture_label)

        self.confidence_label = QLabel("Confidence: 0%")
        info_layout.addWidget(self.confidence_label)

        self.fps_label = QLabel("FPS: 0")
        info_layout.addWidget(self.fps_label)

        info_layout.addStretch()
        layout.addLayout(info_layout)

        panel.setLayout(layout)
        return panel

    def create_translation_panel(self) -> QGroupBox:
        """Create translation output panel"""
        panel = QGroupBox("Translation Output")

        layout = QVBoxLayout()
        layout.setSpacing(10)

        # Current word display
        word_label = QLabel("Current Word:")
        word_label.setFont(QFont('Segoe UI', 11, QFont.Weight.Bold))
        layout.addWidget(word_label)

        self.current_word_display = QLabel("")
        self.current_word_display.setFont(QFont('Segoe UI', 24, QFont.Weight.Bold))
        self.current_word_display.setStyleSheet("""
            QLabel {
                background-color: #e5f3ff;
                border-radius: 6px;
                padding: 15px;
                color: #0078d4;
            }
        """)
        self.current_word_display.setMinimumHeight(60)
        self.current_word_display.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.current_word_display)

        # Translated text display
        text_label = QLabel("Translated Text:")
        text_label.setFont(QFont('Segoe UI', 11, QFont.Weight.Bold))
        layout.addWidget(text_label)

        self.translation_output = QTextEdit()
        self.translation_output.setReadOnly(True)
        self.translation_output.setPlaceholderText("Your translated text will appear here...")
        layout.addWidget(self.translation_output, 1)

        # Control buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

        self.complete_word_button = QPushButton("Complete Word")
        self.complete_word_button.clicked.connect(self.complete_word)
        self.complete_word_button.setEnabled(False)
        button_layout.addWidget(self.complete_word_button)

        self.complete_sentence_button = QPushButton("Complete Sentence")
        self.complete_sentence_button.clicked.connect(self.complete_sentence)
        self.complete_sentence_button.setEnabled(False)
        button_layout.addWidget(self.complete_sentence_button)

        button_layout.addStretch()
        layout.addLayout(button_layout)

        # Clear buttons
        clear_layout = QHBoxLayout()
        clear_layout.setSpacing(10)

        self.undo_button = QPushButton("↶ Undo Letter")
        self.undo_button.clicked.connect(self.undo_letter)
        self.undo_button.setEnabled(False)
        clear_layout.addWidget(self.undo_button)

        self.clear_button = QPushButton("✕ Clear All")
        self.clear_button.clicked.connect(self.clear_translation)
        self.clear_button.setEnabled(False)
        self.clear_button.setStyleSheet("""
            QPushButton {
                background-color: #d13438;
            }
            QPushButton:hover {
                background-color: #a72a2d;
            }
            QPushButton:pressed {
                background-color: #7d1f22;
            }
        """)
        clear_layout.addWidget(self.clear_button)

        clear_layout.addStretch()
        layout.addLayout(clear_layout)

        panel.setLayout(layout)
        return panel

    def create_status_bar(self):
        """Create status bar"""
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")

    def init_components(self):
        """Initialize AI components"""
        try:
            # Hand detector
            self.hand_detector = HandDetector(
                max_num_hands=self.config.get('detection.max_hands', 2),
                min_detection_confidence=self.config.get('detection.min_detection_confidence', 0.7),
                min_tracking_confidence=self.config.get('detection.min_tracking_confidence', 0.5),
            )

            # Gesture recognizer
            model_path = self.config.get('recognition.model_path', '')
            self.gesture_recognizer = GestureRecognizer(
                model_path=model_path if model_path else None,
                confidence_threshold=self.config.get('recognition.confidence_threshold', 0.7),
            )

            # Translator
            self.translator = SignLanguageTranslator(
                language=self.config.get('translation.sign_language', 'ASL'),
                word_timeout=self.config.get('translation.word_timeout', 2.0),
                sentence_timeout=self.config.get('translation.sentence_timeout', 5.0),
            )

            # Video processor
            self.video_processor = VideoProcessor(
                camera_index=self.config.get('video.camera_index', 0),
                resolution=(
                    self.config.get('video.resolution.width', 1280),
                    self.config.get('video.resolution.height', 720),
                )
            )

            logger.info("All components initialized successfully")

        except Exception as e:
            logger.error(f"Failed to initialize components: {e}")
            self.status_bar.showMessage(f"Error: {str(e)}")

    def setup_timers(self):
        """Setup update timers"""
        # FPS counter timer
        self.fps_timer = QTimer()
        self.fps_timer.timeout.connect(self.update_fps)
        self.fps_timer.start(1000)  # Update every second

    def start_camera(self):
        """Start camera and detection"""
        if self.video_processor.start():
            self.is_running = True
            self.start_button.setEnabled(False)
            self.stop_button.setEnabled(True)
            self.snapshot_button.setEnabled(True)
            self.complete_word_button.setEnabled(True)
            self.complete_sentence_button.setEnabled(True)
            self.undo_button.setEnabled(True)
            self.clear_button.setEnabled(True)

            # Start video thread
            self.video_thread = VideoThread(self.video_processor, self.hand_detector)
            self.video_thread.frame_ready.connect(self.process_frame)
            self.video_thread.start()

            self.status_bar.showMessage("Camera started - Ready for detection")
            logger.info("Camera and detection started")
        else:
            self.status_bar.showMessage("Failed to start camera")

    def stop_camera(self):
        """Stop camera and detection"""
        self.is_running = False

        if self.video_thread:
            self.video_thread.stop()
            self.video_thread.wait()

        self.video_processor.stop()

        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.snapshot_button.setEnabled(False)
        self.complete_word_button.setEnabled(False)
        self.complete_sentence_button.setEnabled(False)
        self.undo_button.setEnabled(False)
        self.clear_button.setEnabled(False)

        self.video_label.clear()
        self.video_label.setText("Camera stopped")
        self.status_bar.showMessage("Camera stopped")
        logger.info("Camera and detection stopped")

    def process_frame(self, frame):
        """Process video frame"""
        if not self.is_running or frame is None:
            return

        self.current_frame = frame.copy()

        # Detect hands
        hand_landmarks, annotated_frame = self.hand_detector.detect(frame)

        # Recognize gestures if hands detected
        if hand_landmarks:
            for hand in hand_landmarks:
                hand_features = self.hand_detector.get_hand_features(hand)
                gesture_result = self.gesture_recognizer.recognize(hand_features)

                if gesture_result:
                    # Update gesture display
                    self.gesture_label.setText(f"Gesture: {gesture_result['description']}")
                    self.confidence_label.setText(
                        f"Confidence: {gesture_result['confidence']*100:.1f}%"
                    )

                    # Add to translator
                    translation_status = self.translator.add_gesture(gesture_result['gesture'])

                    # Update translation display
                    self.update_translation_display(translation_status)

        # Display frame
        self.display_frame(annotated_frame)
        self.fps_counter += 1

    def display_frame(self, frame):
        """Display frame in video label"""
        if frame is None:
            return

        # Add FPS overlay if enabled
        if self.toggle_fps_action.isChecked():
            cv2.putText(frame, f"FPS: {self.fps_value}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # Convert frame to QPixmap
        height, width, channel = frame.shape
        bytes_per_line = 3 * width
        q_image = QImage(frame.data, width, height, bytes_per_line, QImage.Format.Format_RGB888)
        q_image = q_image.rgbSwapped()

        # Scale to fit label while maintaining aspect ratio
        pixmap = QPixmap.fromImage(q_image)
        scaled_pixmap = pixmap.scaled(
            self.video_label.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        self.video_label.setPixmap(scaled_pixmap)

    def update_translation_display(self, translation_status):
        """Update translation text displays"""
        self.current_word_display.setText(translation_status['current_word'])
        self.translation_output.setText(translation_status['translated_text'])

    def update_fps(self):
        """Update FPS counter"""
        self.fps_value = self.fps_counter
        self.fps_counter = 0
        self.fps_label.setText(f"FPS: {self.fps_value}")

    def complete_word(self):
        """Manually complete current word"""
        if self.translator:
            self.translator.force_complete_word()
            status = self.translator.get_translation_status()
            self.update_translation_display(status)

    def complete_sentence(self):
        """Manually complete current sentence"""
        if self.translator:
            self.translator.force_complete_sentence()
            status = self.translator.get_translation_status()
            self.update_translation_display(status)

    def undo_letter(self):
        """Undo last letter"""
        if self.translator:
            self.translator.undo_last_letter()
            status = self.translator.get_translation_status()
            self.update_translation_display(status)

    def clear_translation(self):
        """Clear all translation"""
        if self.translator:
            self.translator.clear_all()
            self.current_word_display.setText("")
            self.translation_output.clear()

    def take_snapshot(self):
        """Take snapshot of current frame"""
        if self.current_frame is not None:
            from datetime import datetime
            from ..utils.helpers import get_documents_dir

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"snapshot_{timestamp}.png"
            filepath = get_documents_dir() / "AISignTranslator" / filename
            filepath.parent.mkdir(parents=True, exist_ok=True)

            if self.video_processor.save_frame(self.current_frame, str(filepath)):
                self.status_bar.showMessage(f"Snapshot saved: {filename}")

    def export_translation(self):
        """Export translation to file"""
        from PyQt6.QtWidgets import QFileDialog
        from datetime import datetime

        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Export Translation",
            f"translation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            "Text Files (*.txt);;All Files (*)"
        )

        if filename and self.translator:
            if self.translator.export_text(filename):
                self.status_bar.showMessage(f"Translation exported to {filename}")

    def show_settings(self):
        """Show settings dialog"""
        from .settings_dialog import SettingsDialog
        dialog = SettingsDialog(self.config, self)
        if dialog.exec():
            # Reload configuration
            self.config.load()
            self.status_bar.showMessage("Settings updated")

    def show_about(self):
        """Show about dialog"""
        from .about_dialog import AboutDialog
        dialog = AboutDialog(self)
        dialog.exec()

    def show_help(self):
        """Show help/user guide"""
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.information(
            self,
            "User Guide",
            "AI Sign Language Translator - User Guide\n\n"
            "1. Click 'Start Camera' to begin\n"
            "2. Show sign language gestures to the camera\n"
            "3. Detected gestures will appear in the translation panel\n"
            "4. Use 'Complete Word' to finish typing a word\n"
            "5. Use 'Complete Sentence' to finish a sentence\n\n"
            "Supported Gestures:\n"
            "- ASL Alphabet (A-Z)\n"
            "- Common words (Hello, Thank You, etc.)\n\n"
            "For more information, visit the documentation."
        )

    def closeEvent(self, event):
        """Handle window close event"""
        if self.is_running:
            self.stop_camera()

        # Clean up resources
        if self.hand_detector:
            self.hand_detector.close()

        # Save configuration
        self.config.save()

        logger.info("Application closed")
        event.accept()
