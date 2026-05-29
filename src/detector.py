"""
PhoneDetector — uses MediaPipe ObjectDetector to find cell phones.
"""

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision as mp_vision
from dataclasses import dataclass
from typing import List, Tuple
import urllib.request
import os

from config.settings import Settings

MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/"
    "object_detector/efficientdet_lite0/float32/latest/efficientdet_lite0.tflite"
)
MODEL_PATH = "assets/efficientdet_lite0.tflite"


@dataclass
class Detection:
    label: str
    score: float
    bbox: Tuple[int, int, int, int]   # x, y, w, h  (pixel coords)


class PhoneDetector:
    def __init__(self, settings: Settings):
        self.settings = settings
        self._ensure_model()

        base_opts = mp_python.BaseOptions(model_asset_path=MODEL_PATH)
        opts = mp_vision.ObjectDetectorOptions(
            base_options=base_opts,
            score_threshold=settings.DETECTION_CONFIDENCE,
            category_allowlist=["cell phone"],
        )
        self.detector = mp_vision.ObjectDetector.create_from_options(opts)

    # ── public ──────────────────────────────────────────────────────────────

    def detect(self, frame) -> List[Detection]:
        """Return a list of phone detections for the given BGR frame."""
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = self.detector.detect(mp_image)

        detections: List[Detection] = []
        h, w = frame.shape[:2]

        for det in result.detections:
            category = det.categories[0]
            bb = det.bounding_box
            x = int(bb.origin_x)
            y = int(bb.origin_y)
            bw = int(bb.width)
            bh = int(bb.height)
            detections.append(
                Detection(
                    label=category.category_name,
                    score=round(category.score, 2),
                    bbox=(x, y, bw, bh),
                )
            )
        return detections

    def draw(self, frame, detections: List[Detection]):
        """Draw bounding boxes & labels onto the frame (in-place copy)."""
        out = frame.copy()
        color = self.settings.BOX_COLOR
        thickness = self.settings.BOX_THICKNESS

        for det in detections:
            x, y, w, h = det.bbox
            cv2.rectangle(out, (x, y), (x + w, y + h), color, thickness)

            label_text = f"📱 {det.label} {det.score:.0%}"
            (tw, th), _ = cv2.getTextSize(label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)
            cv2.rectangle(out, (x, y - th - 10), (x + tw + 6, y), color, -1)
            cv2.putText(
                out,
                label_text,
                (x + 3, y - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                self.settings.LABEL_COLOR,
                2,
            )
        return out

    # ── private ─────────────────────────────────────────────────────────────

    @staticmethod
    def _ensure_model():
        if not os.path.exists(MODEL_PATH):
            print("⬇️  Downloading MediaPipe EfficientDet model (~13 MB)…")
            os.makedirs("assets", exist_ok=True)
            urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
            print("✅ Model downloaded.")
