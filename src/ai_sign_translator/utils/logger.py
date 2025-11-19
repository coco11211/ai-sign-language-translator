"""
Logging Configuration Module
Sets up application-wide logging
"""

import os
import sys
from pathlib import Path
from loguru import logger
from typing import Optional


def setup_logger(
    log_level: str = "INFO",
    log_file: Optional[str] = None,
    rotation: str = "10 MB",
    retention: str = "1 week",
) -> None:
    """
    Setup application logger with file and console output

    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Path to log file (None for default)
        rotation: Log rotation size/time
        retention: Log retention period
    """
    # Remove default handler
    logger.remove()

    # Console handler with color
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level=log_level,
        colorize=True,
    )

    # File handler if specified
    if log_file is None:
        log_file = get_default_log_path()

    # Create log directory
    os.makedirs(os.path.dirname(log_file), exist_ok=True)

    logger.add(
        log_file,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level=log_level,
        rotation=rotation,
        retention=retention,
        compression="zip",
    )

    logger.info(f"Logger initialized at level {log_level}")
    logger.info(f"Log file: {log_file}")


def get_default_log_path() -> str:
    """Get default log file path based on OS"""
    if os.name == 'nt':  # Windows
        app_data = os.getenv('APPDATA')
        log_dir = os.path.join(app_data, 'AISignLanguageTranslator', 'logs')
    else:  # Linux/Mac
        home = os.path.expanduser('~')
        log_dir = os.path.join(home, '.local', 'share', 'ai-sign-translator', 'logs')

    os.makedirs(log_dir, exist_ok=True)
    return os.path.join(log_dir, 'app.log')


def get_logger(name: str):
    """
    Get a logger instance with specific name

    Args:
        name: Logger name (usually __name__)

    Returns:
        Logger instance
    """
    return logger.bind(name=name)
