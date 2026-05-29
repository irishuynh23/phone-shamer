"""
Camera — wraps OpenCV VideoCapture for clean frame access.
"""

import cv2
from config.settings import Settings


class Camera:
    def __init__(self, index: int = 0):
        self.cap = cv2.VideoCapture(index)
        if not self.cap.isOpened():
            raise RuntimeError(f"❌ Cannot open camera at index {index}")

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    def read(self):
        """Return a frame, or None on failure."""
        ret, frame = self.cap.read()
        return frame if ret else None

    def release(self):
        self.cap.release()
