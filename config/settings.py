"""
Settings — tweak detection & shaming behaviour here.
"""

from dataclasses import dataclass, field
from typing import List, Tuple


@dataclass
class Settings:
    # ── Camera ──────────────────────────────────────────────────────────────
    CAMERA_INDEX: int = 0
    FRAME_WIDTH: int = 1280
    FRAME_HEIGHT: int = 720

    # ── MediaPipe Object Detection ───────────────────────────────────────────
    # MediaPipe model: 0 = EfficientDet-Lite0 (fast), 2 = EfficientDet-Lite2
    MODEL_COMPLEXITY: int = 0
    DETECTION_CONFIDENCE: float = 0.5
    # COCO class label for 'cell phone' is 77
    PHONE_CLASS_ID: int = 77

    # ── Bounding Box ─────────────────────────────────────────────────────────
    BOX_COLOR: Tuple[int, int, int] = (0, 0, 255)       # red (BGR)
    BOX_THICKNESS: int = 3
    LABEL_COLOR: Tuple[int, int, int] = (255, 255, 255) # white

    # ── Shaming ──────────────────────────────────────────────────────────────
    SHAME_MESSAGES: List[str] = field(default_factory=lambda: [
        "PUT DOWN THE PHONE! 😤",
        "CAUGHT YOU! 📱",
        "PHONE DETECTED. SHAME! 🔔",
        "NO PHONES ALLOWED! 🚫",
        "REALLY?! RIGHT NOW?! 😠",
        "TOUCH GRASS, NOT SCREENS! 🌿",
    ])
    # Log detections to file
    ENABLE_LOGGING: bool = True
    LOG_FILE: str = "logs/detections.log"

    # Cooldown between shame messages (seconds)
    SHAME_COOLDOWN: float = 3.0

    # ── Overlay ───────────────────────────────────────────────────────────────
    OVERLAY_ALPHA: float = 0.35   # red flash intensity
