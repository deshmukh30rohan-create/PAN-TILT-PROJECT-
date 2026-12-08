# Hand-Controlled Pan-Tilt Tracker — Session Notes

## Hardware & Wiring
- **Controller:** Arduino Uno (`/dev/ttyACM0`, user added to `dialout` group)
- **Servos:** Dual SG90 servos (Pan on Pin 10, Tilt on Pin 11, shared `GND`)
- **Vision Host:** HP 255 G10 laptop running Ubuntu with webcam

## Software Stack
- **Arduino IDE 2.3.11:** Installed via AppImage with `libfuse2` and `--no-sandbox`; flashed `<pan,tilt>\n` serial servo firmware at `115200` baud.
- **Conda Environment (`pantilt_vision`):** Uses OpenCV (`cv2`), `pyserial`, and MediaPipe Tasks API (`HandLandmarker` with `hand_landmarker.task`) in `vision/hand_pantilt.py`.

## Key Fixes & Workflow
- Resolved `Permission denied` on `/dev/ttyACM0` by adding user to `dialout` and starting a fresh login session.
- Replaced legacy `mp.solutions` with MediaPipe `HandLandmarker` (`running_mode=VIDEO`) and downloaded `hand_landmarker.task` via Python.
- Fixed script indentation and ensured Arduino IDE / Serial Monitor is closed before running `python vision/hand_pantilt.py`.
