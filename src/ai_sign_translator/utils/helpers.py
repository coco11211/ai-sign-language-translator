"""
Helper Functions Module
Utility functions for the application
"""

import os
import sys
from pathlib import Path
from typing import Optional


def get_app_version() -> str:
    """Get application version"""
    return "1.0.0"


def get_resource_path(relative_path: str) -> str:
    """
    Get absolute path to resource, works for dev and PyInstaller

    Args:
        relative_path: Relative path to resource

    Returns:
        Absolute path to resource
    """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        # Development mode
        base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

    return os.path.join(base_path, relative_path)


def get_data_dir() -> Path:
    """Get application data directory"""
    if os.name == 'nt':  # Windows
        app_data = os.getenv('APPDATA')
        data_dir = Path(app_data) / 'AISignLanguageTranslator'
    else:  # Linux/Mac
        home = Path.home()
        data_dir = home / '.local' / 'share' / 'ai-sign-translator'

    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir


def get_documents_dir() -> Path:
    """Get user documents directory"""
    if os.name == 'nt':  # Windows
        import winreg
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r'Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders'
            )
            docs_dir = Path(winreg.QueryValueEx(key, 'Personal')[0])
            winreg.CloseKey(key)
        except:
            docs_dir = Path.home() / 'Documents'
    else:  # Linux/Mac
        docs_dir = Path.home() / 'Documents'

    return docs_dir


def format_time(seconds: float) -> str:
    """
    Format seconds to human-readable time

    Args:
        seconds: Time in seconds

    Returns:
        Formatted time string
    """
    if seconds < 60:
        return f"{seconds:.1f}s"
    elif seconds < 3600:
        mins = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{mins}m {secs}s"
    else:
        hours = int(seconds // 3600)
        mins = int((seconds % 3600) // 60)
        return f"{hours}h {mins}m"


def format_bytes(bytes: int) -> str:
    """
    Format bytes to human-readable size

    Args:
        bytes: Size in bytes

    Returns:
        Formatted size string
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024.0:
            return f"{bytes:.1f} {unit}"
        bytes /= 1024.0
    return f"{bytes:.1f} PB"


def ensure_dir(directory: str) -> bool:
    """
    Ensure directory exists

    Args:
        directory: Directory path

    Returns:
        True if directory exists or was created
    """
    try:
        os.makedirs(directory, exist_ok=True)
        return True
    except Exception:
        return False


def is_windows_11() -> bool:
    """Check if running on Windows 11"""
    if os.name != 'nt':
        return False

    try:
        import platform
        version = platform.version()
        # Windows 11 has build number >= 22000
        build = int(version.split('.')[-1])
        return build >= 22000
    except:
        return False


def get_camera_list() -> list:
    """
    Get list of available cameras

    Returns:
        List of camera indices
    """
    import cv2

    cameras = []
    for i in range(10):  # Check first 10 indices
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            cameras.append(i)
            cap.release()

    return cameras
