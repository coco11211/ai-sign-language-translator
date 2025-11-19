"""
Hand Detection Module using MediaPipe
Detects hands in real-time video and extracts landmarks
"""

import cv2
import mediapipe as mp
import numpy as np
from typing import Optional, List, Tuple, Dict
from loguru import logger


class HandDetector:
    """Real-time hand detection and landmark extraction using MediaPipe"""

    def __init__(
        self,
        max_num_hands: int = 2,
        min_detection_confidence: float = 0.7,
        min_tracking_confidence: float = 0.5,
    ):
        """
        Initialize the hand detector

        Args:
            max_num_hands: Maximum number of hands to detect
            min_detection_confidence: Minimum confidence for hand detection
            min_tracking_confidence: Minimum confidence for hand tracking
        """
        self.max_num_hands = max_num_hands
        self.min_detection_confidence = min_detection_confidence
        self.min_tracking_confidence = min_tracking_confidence

        # Initialize MediaPipe Hands
        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )

        logger.info(f"HandDetector initialized with max_hands={max_num_hands}")

    def detect(self, frame: np.ndarray) -> Tuple[Optional[List], np.ndarray]:
        """
        Detect hands in the given frame

        Args:
            frame: Input BGR image from camera

        Returns:
            Tuple of (hand_landmarks_list, annotated_frame)
        """
        if frame is None or frame.size == 0:
            logger.warning("Empty frame received")
            return None, frame

        # Convert BGR to RGB for MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb_frame.flags.writeable = False

        # Process the frame
        results = self.hands.process(rgb_frame)

        # Convert back to BGR for display
        rgb_frame.flags.writeable = True
        annotated_frame = cv2.cvtColor(rgb_frame, cv2.COLOR_RGB2BGR)

        # Draw hand landmarks if detected
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                self.mp_drawing.draw_landmarks(
                    annotated_frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS,
                    self.mp_drawing_styles.get_default_hand_landmarks_style(),
                    self.mp_drawing_styles.get_default_hand_connections_style(),
                )

        return results.multi_hand_landmarks, annotated_frame

    def extract_landmarks(self, hand_landmarks) -> np.ndarray:
        """
        Extract normalized landmark coordinates from detected hand

        Args:
            hand_landmarks: MediaPipe hand landmarks object

        Returns:
            Numpy array of shape (21, 3) containing x, y, z coordinates
        """
        if hand_landmarks is None:
            return np.zeros((21, 3))

        landmarks = []
        for landmark in hand_landmarks.landmark:
            landmarks.append([landmark.x, landmark.y, landmark.z])

        return np.array(landmarks)

    def get_hand_features(self, hand_landmarks) -> Dict[str, any]:
        """
        Extract detailed hand features for gesture recognition

        Args:
            hand_landmarks: MediaPipe hand landmarks object

        Returns:
            Dictionary containing hand features
        """
        if hand_landmarks is None:
            return {}

        landmarks = self.extract_landmarks(hand_landmarks)

        # Calculate hand bounding box
        x_coords = landmarks[:, 0]
        y_coords = landmarks[:, 1]

        bbox = {
            'x_min': float(np.min(x_coords)),
            'x_max': float(np.max(x_coords)),
            'y_min': float(np.min(y_coords)),
            'y_max': float(np.max(y_coords)),
        }

        # Calculate hand size (bounding box diagonal)
        width = bbox['x_max'] - bbox['x_min']
        height = bbox['y_max'] - bbox['y_min']
        hand_size = np.sqrt(width**2 + height**2)

        # Calculate finger tip positions (thumb, index, middle, ring, pinky)
        finger_tips = landmarks[[4, 8, 12, 16, 20]]

        # Calculate palm center (approximate)
        palm_landmarks = landmarks[[0, 1, 5, 9, 13, 17]]
        palm_center = np.mean(palm_landmarks, axis=0)

        return {
            'landmarks': landmarks,
            'bbox': bbox,
            'hand_size': float(hand_size),
            'finger_tips': finger_tips,
            'palm_center': palm_center,
            'width': float(width),
            'height': float(height),
        }

    def normalize_landmarks(self, landmarks: np.ndarray) -> np.ndarray:
        """
        Normalize landmarks relative to palm center and hand size

        Args:
            landmarks: Raw landmark coordinates

        Returns:
            Normalized landmarks
        """
        if landmarks.size == 0:
            return landmarks

        # Get palm center (wrist + base of fingers)
        palm_indices = [0, 1, 5, 9, 13, 17]
        palm_center = np.mean(landmarks[palm_indices], axis=0)

        # Translate to origin
        normalized = landmarks - palm_center

        # Scale by hand size
        max_dist = np.max(np.linalg.norm(normalized, axis=1))
        if max_dist > 0:
            normalized = normalized / max_dist

        return normalized

    def close(self):
        """Release resources"""
        if self.hands:
            self.hands.close()
            logger.info("HandDetector closed")

    def __del__(self):
        """Destructor to ensure resources are released"""
        self.close()
