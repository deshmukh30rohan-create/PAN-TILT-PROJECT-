import time
import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision
import serial

MODEL_PATH = "/home/rohan/models/hand_landmarker.task"
SERIAL_PORT = "/dev/ttyACM0"
BAUD_RATE = 115200

HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17),
]

ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.1)
time.sleep(2.0)  # Wait for Arduino Uno auto-reset after opening serial

base_options = mp_python.BaseOptions(model_asset_path=MODEL_PATH)
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.6,
    min_hand_presence_confidence=0.6,
    min_tracking_confidence=0.6,
)

cap = cv2.VideoCapture(0)
last_send = 0.0
send_interval = 0.03  # ~33 Hz updates to Arduino
start_time = time.monotonic()

with vision.HandLandmarker.create_from_options(options) as landmarker:
    while cap.isOpened():
        ok, frame = cap.read()
        if not ok:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        timestamp_ms = int((time.monotonic() - start_time) * 1000)

        result = landmarker.detect_for_video(mp_image, timestamp_ms)

        if result.hand_landmarks:
            hand_lms = result.hand_landmarks[0]
            pts = [(int(lm.x * w), int(lm.y * h)) for lm in hand_lms]

            for a, b in HAND_CONNECTIONS:
                cv2.line(frame, pts[a], pts[b], (255, 200, 0), 2)
            for pt in pts:
                cv2.circle(frame, pt, 3, (0, 255, 255), -1)

            # Landmark 8 = index fingertip (normalized 0.0 to 1.0)
            tip = hand_lms[8]
            px, py = int(tip.x * w), int(tip.y * h)
            cv2.circle(frame, (px, py), 10, (0, 255, 0), -1)

            pan_angle = max(0, min(180, int((1.0 - tip.x) * 180)))
            tilt_angle = max(0, min(180, int(tip.y * 180)))

            now = time.time()
            if now - last_send >= send_interval:
                ser.write(f"<{pan_angle},{tilt_angle}>\n".encode("utf-8"))
                last_send = now

        cv2.imshow("Hand Pan-Tilt Control (Press Q to quit)", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
ser.close()
cv2.destroyAllWindows()
