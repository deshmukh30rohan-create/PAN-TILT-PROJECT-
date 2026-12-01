# PAN-TILT-PROJECT-

Arduino Uno pan-tilt servo test sketches (VCC to 5V, GND to GND, pan on pin 10, tilt on pin 11).

## Versions & Differences
- `v1_basic_servo_test.ino`: Sequential test (30°–150° pan, 45°–135° tilt, centered at 90°).
- `v2_smooth_max_range.ino`: Added `smoothMove()` stepping 1° at a time (12 ms) across 0°–180°.
- `v3_faster_smooth_sweep.ino`: Lowered `stepDelayMs` from 12 to 3 and shortened delays for faster sweeps.
- `v4_eased_microseconds.ino`: Switched to `writeMicroseconds()` (500–2500 µs) with 25% ease-in and 25% ease-out.
- `v5_continuous_pan_tilt.ino`: Added `AxisMotion` and `updateAxis()` for continuous, non-blocking pan and tilt motion.
