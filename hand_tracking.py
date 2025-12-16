import cv2
import mediapipe as mp
import math
import os

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

# Mesafe sınırları (kendimize göre ayarladık)
MIN_DIST = 30
MAX_DIST = 250

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        hand_landmarks = results.multi_hand_landmarks[0]

        # Başparmak (4) – İşaret parmağı (8)
        x1 = int(hand_landmarks.landmark[4].x * w)
        y1 = int(hand_landmarks.landmark[4].y * h)
        x2 = int(hand_landmarks.landmark[8].x * w)
        y2 = int(hand_landmarks.landmark[8].y * h)

        length = math.hypot(x2 - x1, y2 - y1)

        # Mesafeyi 0–100 ses aralığına çevir
        volume = int(
            max(0, min(100,
                (length - MIN_DIST) / (MAX_DIST - MIN_DIST) * 100
            ))
        )

        # macOS sesini ayarla
        os.system(f"osascript -e 'set volume output volume {volume}'")

        # Görsel çizimler
        cv2.circle(frame, (x1, y1), 10, (0, 255, 0), cv2.FILLED)
        cv2.circle(frame, (x2, y2), 10, (0, 255, 0), cv2.FILLED)
        cv2.line(frame, (x1, y1), (x2, y2), (255, 0, 255), 3)

        cv2.putText(
            frame,
            f"Ses: {volume}",
            (30, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Hand Volume Control (macOS)", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

