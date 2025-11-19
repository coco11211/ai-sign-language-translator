"""
Unit tests for GestureRecognizer module
"""

import pytest
import numpy as np
from ai_sign_translator.core.gesture_recognizer import GestureRecognizer


class TestGestureRecognizer:
    """Test suite for GestureRecognizer class"""

    @pytest.fixture
    def recognizer(self):
        """Create GestureRecognizer instance"""
        return GestureRecognizer()

    def test_initialization(self, recognizer):
        """Test recognizer initialization"""
        assert recognizer is not None
        assert recognizer.confidence_threshold == 0.7
        assert recognizer.model is None  # No model loaded

    def test_get_supported_gestures(self, recognizer):
        """Test getting supported gestures"""
        gestures = recognizer.get_supported_gestures()

        assert isinstance(gestures, list)
        assert len(gestures) > 0
        assert 'A' in gestures
        assert 'HELLO' in gestures

    def test_get_gesture_description(self, recognizer):
        """Test gesture descriptions"""
        desc_a = recognizer.get_gesture_description('A')
        assert desc_a == 'Letter A'

        desc_hello = recognizer.get_gesture_description('HELLO')
        assert desc_hello == 'Hello'

    def test_recognize_empty_features(self, recognizer):
        """Test recognition with empty features"""
        features = {}
        result = recognizer.recognize(features)
        assert result is None

    def test_recognize_invalid_features(self, recognizer):
        """Test recognition with invalid features"""
        features = {'invalid': 'data'}
        result = recognizer.recognize(features)
        assert result is None

    def test_add_to_history(self, recognizer):
        """Test gesture history"""
        gesture_result = {
            'gesture': 'A',
            'confidence': 0.9,
            'description': 'Letter A'
        }

        recognizer.add_to_history(gesture_result)
        assert len(recognizer.gesture_history) == 1
        assert recognizer.gesture_history[0] == 'A'

    def test_clear_history(self, recognizer):
        """Test clearing history"""
        gesture_result = {'gesture': 'A', 'confidence': 0.9}
        recognizer.add_to_history(gesture_result)
        recognizer.clear_history()

        assert len(recognizer.gesture_history) == 0


if __name__ == '__main__':
    pytest.main([__file__])
