"""
Main Application Entry Point
AI Sign Language Translator for Windows 11
"""

import sys
import os
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from loguru import logger

from .ui.main_window import MainWindow
from .utils.config import Config
from .utils.logger import setup_logger


def setup_windows11_style(app: QApplication):
    """Configure Windows 11 specific styling"""
    # Enable high DPI scaling
    app.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    # Set application metadata
    app.setApplicationName("AI Sign Language Translator")
    app.setOrganizationName("AI Sign Language Team")
    app.setApplicationVersion("1.0.0")

    # Set Windows 11 fusion style
    app.setStyle("Fusion")


def main():
    """Main application entry point"""
    # Create QApplication
    app = QApplication(sys.argv)

    # Setup Windows 11 styling
    setup_windows11_style(app)

    # Load configuration
    config = Config()

    # Setup logging
    log_level = config.get('advanced.log_level', 'INFO')
    setup_logger(log_level=log_level)

    logger.info("=" * 60)
    logger.info("AI Sign Language Translator - Starting")
    logger.info(f"Version: {config.get('app.version', '1.0.0')}")
    logger.info(f"Python: {sys.version}")
    logger.info(f"Platform: {sys.platform}")
    logger.info("=" * 60)

    try:
        # Create and show main window
        window = MainWindow(config)
        window.show()

        logger.info("Application window displayed")

        # Run application event loop
        exit_code = app.exec()

        logger.info(f"Application exiting with code {exit_code}")
        return exit_code

    except Exception as e:
        logger.exception(f"Fatal error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
