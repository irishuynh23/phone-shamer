"""
Shamer — reacts to phone detections with on-screen messages & logging.
"""

import cv2
import random
import time
import logging
import os
from typing import List

from config.settings import Settings
from src.detector import Detection


class Shamer:
    def __init__(self, settings: Settings):
        self.settings = settings
        self._last_shame_time: float = 0.0
        self._current_message: str = ""

        if settings.ENABLE_LOGGING:
            os.makedirs("logs", exist_ok=True)
            logging.basicConfig(
                filename=settings.LOG_FILE,
                level=logging.INFO,
                format="%(asctime)s  %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )

    def shame(self, frame, detections: List[Detection]):
        """Apply shame overlay and optionally log the event."""
        now = time.time()
        cooldown_elapsed = (now - self._last_shame_time) >= self.settings.SHAME_COOLDOWN

        if cooldown_elapsed:
            self._current_message = random.choice(self.settings.SHAME_MESSAGES)
            self._last_shame_time = now

            if self.settings.ENABLE_LOGGING:
                labels = [d.label for d in detections]
                logging.info(f"Phone detected: {labels}  →  \"{self._current_message}\"")

        self._draw_overlay(frame)
        self._draw_message(frame)

    # ── private ─────────────────────────────────────────────────────────────

    def _draw_overlay(self, frame):
        """Tint the whole frame red."""
        overlay = frame.copy()
        overlay[:] = (0, 0, 200)
        cv2.addWeighted(overlay, self.settings.OVERLAY_ALPHA, frame, 1 - self.settings.OVERLAY_ALPHA, 0, frame)

    def _draw_message(self, frame):
        """Draw the shame message centred at the top of the frame."""
        if not self._current_message:
            return

        h, w = frame.shape[:2]
        font = cv2.FONT_HERSHEY_DUPLEX
        scale = 1.2
        thickness = 3

        (tw, th), _ = cv2.getTextSize(self._current_message, font, scale, thickness)
        x = (w - tw) // 2
        y = th + 30

        # Shadow
        cv2.putText(frame, self._current_message, (x + 2, y + 2), font, scale, (0, 0, 0), thickness + 2)
        # Text
        cv2.putText(frame, self._current_message, (x, y), font, scale, (255, 255, 255), thickness)
