# Hand Gesture Volume Control (macOS)

This project controls the macOS system volume using hand gestures captured from a webcam.

## Technologies
- Python
- OpenCV
- MediaPipe
- AppleScript (macOS)

## How It Works
- The distance between the thumb and index finger is calculated.
- This distance is mapped to a 0–100 volume range.
- macOS system volume is updated in real time.

## Run
```bash
python3 hand_tracking.py