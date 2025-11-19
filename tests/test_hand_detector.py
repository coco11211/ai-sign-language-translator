"""
Unit tests for HandDetector module
"""

import pytest
import numpy as np
import cv2
from ai_sign_translator.core.hand_detector import HandDetector


class TestHandDetector:
    """Test suite for HandDetector class"""

    @pytest.fixture
    def detector(self):
        """Create HandDetector instance"""
        return HandDetector(max_num_hands=2)

    def test_initialization(self, detector):
        """Test detector initialization"""
        assert detector is not None
        assert detector.max_num_hands == 2
        assert detector.min_detection_confidence == 0.7

    def test_detect_empty_frame(self, detector):
        """Test detection with empty frame"""
        frame = None
        landmarks, annotated = detector.detect(frame)
        assert landmarks is None

    def test_detect_no_hands(self, detector):
        """Test detection with no hands in frame"""
        # Create blank frame
        frame = np.zeros((480, 640, 3), dtype=np.uint8)
        landmarks, annotated = detector.detect(frame)

        assert annotated is not None
        assert annotated.shape == frame.shape

    def test_extract_landmarks(self, detector):
        """Test landmark extraction"""
        # This would require mock MediaPipe landmarks
        landmarks = None
        result = detector.extract_landmarks(landmarks)

        assert result.shape == (21, 3)
        assert np.all(result == 0)

    def test_normalize_landmarks(self, detector):
        """Test landmark normalization"""
        # Create dummy landmarks
        landmarks = np.random.rand(21, 3)
        normalized = detector.normalize_landmarks(landmarks)

        assert normalized.shape == landmarks.shape
        # Normalized values should be smaller
        assert np.max(np.abs(normalized)) <= np.max(np.abs(landmarks))

    def test_close(self, detector):
        """Test resource cleanup"""
        detector.close()
        # Should not raise exception


if __name__ == '__main__':
    pytest.main([__file__])
