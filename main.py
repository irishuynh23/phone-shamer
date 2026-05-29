"""
Phone Shamer - Real-time phone detection with MediaPipe & OpenCV
Run: python main.py
"""

from src.detector import PhoneDetector
from src.shamer import Shamer
from src.camera import Camera
from config.settings import Settings
import cv2
import threading

# Shared quit flag
quit_flag = threading.Event()

def listen_for_quit():
    """type 'q' + Enter in terminal to quit."""
    while not quit_flag.is_set():
        try:
            user_input = input()
            if user_input.strip().lower() == "q":
                quit_flag.set()
                break
        except EOFError:
            break

def main():
    settings = Settings()
    camera = Camera(settings.CAMERA_INDEX)
    detector = PhoneDetector(settings)
    shamer = Shamer(settings)

    print("📱 Phone Shamer is watching you... Press 'q' + Enter in terminal to quit.")

    window_name = "Phone Shamer 👁️"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

    listener = threading.Thread(target=listen_for_quit, daemon=True)
    listener.start()

    frame_count = 0

    while not quit_flag.is_set():
        frame = camera.read()
        if frame is None:
            break

        detections = detector.detect(frame)
        frame = detector.draw(frame, detections)

        if detections:
            shamer.shame(frame, detections)

        cv2.imshow(window_name, frame)
        frame_count += 1

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q") or key == 27:  # 'q' or ESC
            4

        if frame_count > 10:
            if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
                break

    quit_flag.set()
    camera.release()
    cv2.destroyAllWindows()
    print("✅ Phone Shamer stopped.")

if __name__ == "__main__":
    main()
