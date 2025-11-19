"""
AI Sign Language Translator
Production-ready Windows 11 application for real-time sign language translation
"""

__version__ = "1.0.0"
__author__ = "AI Sign Language Team"
__license__ = "MIT"

from .core.hand_detector import HandDetector
from .core.gesture_recognizer import GestureRecognizer
from .core.translator import SignLanguageTranslator

__all__ = [
    "HandDetector",
    "GestureRecognizer",
    "SignLanguageTranslator",
]
