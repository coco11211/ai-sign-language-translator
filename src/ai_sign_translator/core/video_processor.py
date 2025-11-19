"""
Video Processing Module
Handles camera input and video frame processing
"""

import cv2
import numpy as np
from typing import Optional, Tuple, Callable
from loguru import logger
import threading
from queue import Queue


class VideoProcessor:
    """Handles video capture and frame processing"""

    def __init__(self, camera_index: int = 0, resolution: Tuple[int, int] = (1280, 720)):
        """
        Initialize video processor

        Args:
            camera_index: Camera device index
            resolution: Video resolution (width, height)
        """
        self.camera_index = camera_index
        self.resolution = resolution
        self.capture = None
        self.is_running = False
        self.frame_queue = Queue(maxsize=2)
        self.processing_thread = None

        logger.info(f"VideoProcessor initialized with camera {camera_index}")

    def start(self) -> bool:
        """
        Start video capture

        Returns:
            True if successful
        """
        try:
            self.capture = cv2.VideoCapture(self.camera_index)

            if not self.capture.isOpened():
                logger.error(f"Failed to open camera {self.camera_index}")
                return False

            # Set resolution
            self.capture.set(cv2.CAP_PROP_FRAME_WIDTH, self.resolution[0])
            self.capture.set(cv2.CAP_PROP_FRAME_HEIGHT, self.resolution[1])

            # Set FPS
            self.capture.set(cv2.CAP_PROP_FPS, 30)

            # Enable auto-focus if available
            self.capture.set(cv2.CAP_PROP_AUTOFOCUS, 1)

            self.is_running = True
            logger.info("Video capture started successfully")
            return True

        except Exception as e:
            logger.error(f"Failed to start video capture: {e}")
            return False

    def read_frame(self) -> Tuple[bool, Optional[np.ndarray]]:
        """
        Read a frame from the camera

        Returns:
            Tuple of (success, frame)
        """
        if not self.capture or not self.is_running:
            return False, None

        try:
            ret, frame = self.capture.read()

            if not ret or frame is None:
                logger.warning("Failed to read frame")
                return False, None

            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)

            return True, frame

        except Exception as e:
            logger.error(f"Error reading frame: {e}")
            return False, None

    def process_frame(
        self,
        frame: np.ndarray,
        processor_func: Optional[Callable] = None
    ) -> np.ndarray:
        """
        Process a frame with optional processing function

        Args:
            frame: Input frame
            processor_func: Optional function to process the frame

        Returns:
            Processed frame
        """
        if frame is None:
            return frame

        # Apply processing function if provided
        if processor_func:
            try:
                frame = processor_func(frame)
            except Exception as e:
                logger.error(f"Frame processing error: {e}")

        return frame

    def add_overlay_text(
        self,
        frame: np.ndarray,
        text: str,
        position: Tuple[int, int] = (10, 30),
        font_scale: float = 1.0,
        color: Tuple[int, int, int] = (0, 255, 0),
        thickness: int = 2,
    ) -> np.ndarray:
        """
        Add text overlay to frame

        Args:
            frame: Input frame
            text: Text to display
            position: Text position (x, y)
            font_scale: Font size scale
            color: Text color (B, G, R)
            thickness: Text thickness

        Returns:
            Frame with text overlay
        """
        cv2.putText(
            frame,
            text,
            position,
            cv2.FONT_HERSHEY_SIMPLEX,
            font_scale,
            color,
            thickness,
            cv2.LINE_AA,
        )
        return frame

    def add_info_panel(
        self,
        frame: np.ndarray,
        info_dict: dict,
        position: Tuple[int, int] = (10, 30),
        line_height: int = 35,
    ) -> np.ndarray:
        """
        Add information panel with multiple lines

        Args:
            frame: Input frame
            info_dict: Dictionary of label: value pairs
            position: Starting position (x, y)
            line_height: Spacing between lines

        Returns:
            Frame with info panel
        """
        x, y = position

        for label, value in info_dict.items():
            text = f"{label}: {value}"
            self.add_overlay_text(frame, text, (x, y))
            y += line_height

        return frame

    def draw_rectangle(
        self,
        frame: np.ndarray,
        bbox: Tuple[int, int, int, int],
        color: Tuple[int, int, int] = (0, 255, 0),
        thickness: int = 2,
    ) -> np.ndarray:
        """
        Draw bounding box on frame

        Args:
            frame: Input frame
            bbox: Bounding box (x1, y1, x2, y2)
            color: Box color (B, G, R)
            thickness: Line thickness

        Returns:
            Frame with rectangle
        """
        x1, y1, x2, y2 = bbox
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness)
        return frame

    def resize_frame(self, frame: np.ndarray, size: Tuple[int, int]) -> np.ndarray:
        """
        Resize frame to specified size

        Args:
            frame: Input frame
            size: Target size (width, height)

        Returns:
            Resized frame
        """
        return cv2.resize(frame, size, interpolation=cv2.INTER_LINEAR)

    def enhance_frame(self, frame: np.ndarray) -> np.ndarray:
        """
        Enhance frame quality (brightness, contrast)

        Args:
            frame: Input frame

        Returns:
            Enhanced frame
        """
        # Convert to LAB color space
        lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)

        # Split channels
        l, a, b = cv2.split(lab)

        # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        l = clahe.apply(l)

        # Merge channels
        enhanced_lab = cv2.merge([l, a, b])

        # Convert back to BGR
        enhanced = cv2.cvtColor(enhanced_lab, cv2.COLOR_LAB2BGR)

        return enhanced

    def get_camera_info(self) -> dict:
        """
        Get camera information

        Returns:
            Dictionary with camera properties
        """
        if not self.capture:
            return {}

        return {
            'width': int(self.capture.get(cv2.CAP_PROP_FRAME_WIDTH)),
            'height': int(self.capture.get(cv2.CAP_PROP_FRAME_HEIGHT)),
            'fps': int(self.capture.get(cv2.CAP_PROP_FPS)),
            'backend': self.capture.getBackendName(),
        }

    def change_camera(self, camera_index: int) -> bool:
        """
        Switch to different camera

        Args:
            camera_index: New camera index

        Returns:
            True if successful
        """
        self.stop()
        self.camera_index = camera_index
        return self.start()

    def save_frame(self, frame: np.ndarray, filepath: str) -> bool:
        """
        Save frame to file

        Args:
            frame: Frame to save
            filepath: Output file path

        Returns:
            True if successful
        """
        try:
            cv2.imwrite(filepath, frame)
            logger.info(f"Frame saved to: {filepath}")
            return True
        except Exception as e:
            logger.error(f"Failed to save frame: {e}")
            return False

    def stop(self):
        """Stop video capture"""
        self.is_running = False

        if self.capture:
            self.capture.release()
            self.capture = None
            logger.info("Video capture stopped")

    def __del__(self):
        """Destructor to ensure resources are released"""
        self.stop()
