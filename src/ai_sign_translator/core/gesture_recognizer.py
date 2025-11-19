"""
Gesture Recognition Module
Recognizes sign language gestures from hand landmarks
"""

import numpy as np
from typing import Optional, Dict, List, Tuple
from loguru import logger
import pickle
import os
from pathlib import Path


class GestureRecognizer:
    """Recognizes sign language gestures from hand landmarks"""

    # Common ASL gestures (alphabet + common words)
    GESTURE_LIBRARY = {
        # Letters A-Z
        'A': 'Letter A',
        'B': 'Letter B',
        'C': 'Letter C',
        'D': 'Letter D',
        'E': 'Letter E',
        'F': 'Letter F',
        'G': 'Letter G',
        'H': 'Letter H',
        'I': 'Letter I',
        'J': 'Letter J',
        'K': 'Letter K',
        'L': 'Letter L',
        'M': 'Letter M',
        'N': 'Letter N',
        'O': 'Letter O',
        'P': 'Letter P',
        'Q': 'Letter Q',
        'R': 'Letter R',
        'S': 'Letter S',
        'T': 'Letter T',
        'U': 'Letter U',
        'V': 'Letter V',
        'W': 'Letter W',
        'X': 'Letter X',
        'Y': 'Letter Y',
        'Z': 'Letter Z',
        # Common words
        'HELLO': 'Hello',
        'GOODBYE': 'Goodbye',
        'THANK_YOU': 'Thank You',
        'PLEASE': 'Please',
        'YES': 'Yes',
        'NO': 'No',
        'HELP': 'Help',
        'SORRY': 'Sorry',
        'LOVE': 'Love',
        'FAMILY': 'Family',
    }

    def __init__(self, model_path: Optional[str] = None, confidence_threshold: float = 0.7):
        """
        Initialize the gesture recognizer

        Args:
            model_path: Path to trained model file (optional)
            confidence_threshold: Minimum confidence for gesture recognition
        """
        self.model_path = model_path
        self.confidence_threshold = confidence_threshold
        self.model = None
        self.gesture_history = []
        self.max_history = 10

        # Load model if path provided
        if model_path and os.path.exists(model_path):
            self.load_model(model_path)
            logger.info(f"Gesture model loaded from {model_path}")
        else:
            logger.warning("No model loaded - using rule-based recognition")

    def load_model(self, model_path: str) -> bool:
        """
        Load a trained gesture recognition model

        Args:
            model_path: Path to the model file

        Returns:
            True if successful, False otherwise
        """
        try:
            with open(model_path, 'rb') as f:
                self.model = pickle.load(f)
            logger.info(f"Model loaded successfully from {model_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            return False

    def recognize(self, hand_features: Dict) -> Optional[Dict[str, any]]:
        """
        Recognize gesture from hand features

        Args:
            hand_features: Dictionary containing hand landmarks and features

        Returns:
            Dictionary with gesture name, confidence, and description
        """
        if not hand_features or 'landmarks' not in hand_features:
            return None

        landmarks = hand_features['landmarks']

        # If model is loaded, use ML-based recognition
        if self.model is not None:
            return self._ml_recognize(landmarks)

        # Otherwise, use rule-based recognition
        return self._rule_based_recognize(hand_features)

    def _ml_recognize(self, landmarks: np.ndarray) -> Optional[Dict[str, any]]:
        """
        Machine learning-based gesture recognition

        Args:
            landmarks: Hand landmark coordinates

        Returns:
            Recognition result with gesture and confidence
        """
        try:
            # Flatten landmarks for model input
            features = landmarks.flatten().reshape(1, -1)

            # Get prediction and confidence
            prediction = self.model.predict(features)[0]
            probabilities = self.model.predict_proba(features)[0]
            confidence = float(np.max(probabilities))

            if confidence < self.confidence_threshold:
                return None

            return {
                'gesture': prediction,
                'confidence': confidence,
                'description': self.GESTURE_LIBRARY.get(prediction, prediction),
                'method': 'ml',
            }
        except Exception as e:
            logger.error(f"ML recognition error: {e}")
            return None

    def _rule_based_recognize(self, hand_features: Dict) -> Optional[Dict[str, any]]:
        """
        Rule-based gesture recognition using geometric features

        Args:
            hand_features: Dictionary containing hand features

        Returns:
            Recognition result
        """
        landmarks = hand_features['landmarks']
        finger_tips = hand_features.get('finger_tips', np.zeros((5, 3)))
        palm_center = hand_features.get('palm_center', np.zeros(3))

        # Calculate finger states (extended or folded)
        finger_states = self._get_finger_states(landmarks)

        # Recognize based on finger states
        gesture = self._match_gesture_pattern(finger_states, landmarks)

        if gesture:
            return {
                'gesture': gesture,
                'confidence': 0.85,  # Rule-based has fixed confidence
                'description': self.GESTURE_LIBRARY.get(gesture, gesture),
                'method': 'rule-based',
            }

        return None

    def _get_finger_states(self, landmarks: np.ndarray) -> List[bool]:
        """
        Determine which fingers are extended

        Args:
            landmarks: Hand landmark coordinates

        Returns:
            List of booleans [thumb, index, middle, ring, pinky]
        """
        # Landmark indices for finger tips and PIP joints
        tip_indices = [4, 8, 12, 16, 20]  # Thumb, Index, Middle, Ring, Pinky
        pip_indices = [3, 6, 10, 14, 18]  # Previous joints

        states = []

        # For thumb, check x-distance (different orientation)
        thumb_extended = abs(landmarks[4][0] - landmarks[3][0]) > 0.05
        states.append(thumb_extended)

        # For other fingers, check y-distance
        for i in range(1, 5):
            tip_y = landmarks[tip_indices[i]][1]
            pip_y = landmarks[pip_indices[i]][1]
            extended = tip_y < pip_y - 0.05  # Tip is above PIP joint
            states.append(extended)

        return states

    def _match_gesture_pattern(self, finger_states: List[bool], landmarks: np.ndarray) -> Optional[str]:
        """
        Match finger pattern to known gestures

        Args:
            finger_states: Boolean list of finger extension states
            landmarks: Hand landmark coordinates

        Returns:
            Gesture name if matched
        """
        # Pattern matching for common gestures
        thumb, index, middle, ring, pinky = finger_states

        # Letter recognition patterns
        if not thumb and not index and not middle and not ring and not pinky:
            return 'A'  # Closed fist

        if thumb and index and middle and ring and pinky:
            return 'B'  # All fingers extended

        if not thumb and index and not middle and not ring and not pinky:
            return 'D'  # Only index finger

        if not thumb and not index and not middle and not ring and pinky:
            return 'I'  # Only pinky

        if not thumb and index and middle and not ring and not pinky:
            return 'V'  # Peace sign

        if thumb and not index and not middle and not ring and pinky:
            return 'Y'  # Shaka sign

        if thumb and index and not middle and not ring and not pinky:
            return 'L'  # L-shape

        # Common words
        if thumb and index and middle and not ring and not pinky:
            return 'HELLO'  # Three fingers up

        return None

    def add_to_history(self, gesture_result: Optional[Dict]):
        """
        Add gesture to recognition history for smoothing

        Args:
            gesture_result: Recognition result dictionary
        """
        if gesture_result:
            self.gesture_history.append(gesture_result['gesture'])
            if len(self.gesture_history) > self.max_history:
                self.gesture_history.pop(0)

    def get_stable_gesture(self) -> Optional[str]:
        """
        Get most common gesture from recent history (temporal smoothing)

        Returns:
            Most frequently detected gesture
        """
        if not self.gesture_history:
            return None

        # Count occurrences
        from collections import Counter
        gesture_counts = Counter(self.gesture_history)
        most_common = gesture_counts.most_common(1)[0]

        # Require at least 60% consistency
        if most_common[1] / len(self.gesture_history) >= 0.6:
            return most_common[0]

        return None

    def clear_history(self):
        """Clear gesture history"""
        self.gesture_history.clear()

    def get_supported_gestures(self) -> List[str]:
        """Get list of supported gesture names"""
        return list(self.GESTURE_LIBRARY.keys())

    def get_gesture_description(self, gesture: str) -> str:
        """Get human-readable description of gesture"""
        return self.GESTURE_LIBRARY.get(gesture, gesture)
