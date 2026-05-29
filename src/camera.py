"""
Camera — wraps OpenCV VideoCapture for clean frame access.
"""

import cv2
from config.settings import Settings


class Camera:
    def __init__(self, settings: Settings):
        self.cap = cv2.VideoCapture(settings.CAMERA_INDEX)
        if not self.cap.isOpened():
            raise RuntimeError(f"❌ Cannot open camera at index {settings.CAMERA_INDEX}")

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, settings.FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, settings.FRAME_HEIGHT)

    def read(self):
        """Return a frame, or None on failure."""
        ret, frame = self.cap.read()
        return frame if ret else None

    def release(self):
        self.cap.release()
