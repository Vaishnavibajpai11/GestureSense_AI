import cv2
import mediapipe as mp
import csv
import os

# ------------------------
# Change this label each time
# ------------------------
LABEL = "Z"

# ------------------------
# MediaPipe setup
# ------------------------
mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# ------------------------
# Webcam
# ------------------------
cap = cv2.VideoCapture(0)

file_exists = os.path.isfile("dataset.csv")

with open("dataset.csv", "a", newline="") as f:

    writer = csv.writer(f)

    while True:

        success, frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        results = hands.process(rgb)

        if results.multi_hand_landmarks:

            hand = results.multi_hand_landmarks[0]

            features = []

            for landmark in hand.landmark:

                features.extend([
                    landmark.x,
                    landmark.y,
                    landmark.z
                ])

            row = features + [LABEL]

            writer.writerow(row)

            cv2.putText(
                frame,
                f"Collecting: {LABEL}",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        cv2.imshow("Dataset Collection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()