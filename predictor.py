import cv2
import mediapipe as mp
import joblib

# Load model
model = joblib.load("sign_language_model.pkl")

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)


def process_frame(frame):
    """
    Takes a camera frame and returns:
    frame, prediction, confidence
    """

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    prediction = "No Sign Detected"
    confidence = 0.0

    if results.multi_hand_landmarks:

        hand = results.multi_hand_landmarks[0]

        features = []

        for landmark in hand.landmark:
            features.extend([
                landmark.x,
                landmark.y,
                landmark.z
            ])

        prediction = model.predict([features])[0]

        probabilities = model.predict_proba([features])[0]
        confidence = max(probabilities) * 100

        mp_draw.draw_landmarks(
            frame,
            hand,
            mp_hands.HAND_CONNECTIONS
        )

    return frame, prediction, confidence