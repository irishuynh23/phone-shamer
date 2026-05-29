# Phone Shamer

Real-time phone detection that shames you for using your phone. Built with **OpenCV** and **MediaPipe ObjectDetector** (EfficientDet-Lite0, COCO `cell phone` class).

## Features

- **Webcam capture:** OpenCV reads live frames from your default camera (configurable index in `config/settings.py`).
- **Phone detection:** MediaPipe ObjectDetector with a confidence threshold; only the `cell phone` category is allowed.
- **Bounding boxes:** Draws labels and scores on each detection.
- **Shame overlay:** Red tint plus random on-screen messages, with a cooldown so messages do not fire every frame.
- **Detection log:** Optional timestamped log to `logs/detections.log`.
- **Configurable:** Messages, confidence, cooldown, overlay intensity, and logging in `config/settings.py`.

## Demo

![Phone Shamer demo](./demo/phone-shamer-demo.gif)

## Architecture

```mermaid
flowchart LR
  Cam[Webcam] --> CV[OpenCV capture]
  CV --> Det[MediaPipe ObjectDetector]
  Det -->|cell phone| Shame[Shamer overlay + log]
  Shame --> UI[OpenCV window]
```

- **Capture** runs every frame; there is no separate ingest step.
- **Detection** uses a local EfficientDet-Lite0 TFLite model in `assets/` (auto-downloaded on first run).
- **Shamer** applies the red overlay and message when at least one phone is detected.

## Tech stack

- **Computer vision:** OpenCV (camera, display, overlays)
- **Detection:** MediaPipe Tasks (EfficientDet-Lite0, TFLite)
- **Runtime:** Python 3.10+ (tested with 3.11–3.14)

## Quick start

### 1. Install and run

```bash
cd phone-shamer
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

The MediaPipe model (~13 MB) downloads automatically on first run if it is not already in `assets/`.

### 2. Use the app

1. Allow **Camera** access when prompted (macOS: Terminal or your IDE).
2. Hold a phone in view — bounding boxes, red overlay, and shame messages appear on detection.
3. Quit with **`q`** or **Esc** in the video window, **`q` + Enter** in the terminal, or by closing the window.

Tune behavior in `config/settings.py` (e.g. `DETECTION_CONFIDENCE`, `SHAME_MESSAGES`, `SHAME_COOLDOWN`).

## Project structure

```
phone-shamer/
├── main.py               # Entry point
├── requirements.txt
├── config/
│   └── settings.py       # Tuneable parameters
├── src/
│   ├── camera.py         # OpenCV camera wrapper
│   ├── detector.py       # MediaPipe phone detection
│   └── shamer.py         # Shame overlay & logging
├── demo/
│   └── phone-shamer-demo.gif
├── assets/
│   └── efficientdet_lite0.tflite   # auto-downloaded on first run
└── logs/                 # detections.log at runtime (gitignored)
```

## Troubleshooting

- **Camera won’t open**
  - Check `CAMERA_INDEX` in `config/settings.py` (try `0`, `1`, …).
  - Grant camera permission to Terminal or your IDE (macOS **System Settings → Privacy & Security → Camera**).

- **No detections or too many false positives**
  - Adjust `DETECTION_CONFIDENCE` (higher = stricter).
  - Only the COCO **cell phone** class is detected — remotes or phone-like objects may trigger false positives.

- **Laggy video**
  - Lower `FRAME_WIDTH` / `FRAME_HEIGHT` in `config/settings.py` (note: `camera.py` currently uses 1280×720; align code if you change those values).

- **Demo GIF not showing in Cursor preview**
  - Large local GIFs often fail in the editor preview; the file should render on GitHub after push. Open `demo/phone-shamer-demo.gif` directly to verify it plays.
