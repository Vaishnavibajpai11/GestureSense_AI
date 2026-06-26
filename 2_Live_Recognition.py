import streamlit as st
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase
import mediapipe as mp
import cv2
import av
import time

# -----------------------------
# MediaPipe Setup
# -----------------------------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

# -----------------------------
# Video Processor
# -----------------------------
class SignLanguageProcessor(VideoProcessorBase):

    def __init__(self):
        self.sentence = []
        self.last_gesture = ""
        self.last_time = 0

    def detect_gesture(self, hand_landmarks, num_hands):

        tips = [4, 8, 12, 16, 20]
        fingers = []

        # Thumb
        if hand_landmarks.landmark[tips[0]].x < hand_landmarks.landmark[tips[0] - 1].x:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other fingers
        for i in range(1, 5):
            if hand_landmarks.landmark[tips[i]].y < hand_landmarks.landmark[tips[i] - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)

        # -------------------------
        # SIMPLE DEMO MAPPING
        # -------------------------

        if fingers == [0,0,0,0,0]:
            return "AM"

        elif fingers == [1,1,1,1,1]:
            return "HELLO"

        elif fingers == [0,1,1,0,0]:
            return "INDIAN"

        elif fingers == [1,0,0,0,0]:
            return "I"

        elif num_hands == 2:
            return "HOW"

        else:
            return "UNKNOWN"

    def recv(self, frame):

        img = frame.to_ndarray(format="bgr24")

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)

        gesture_text = "No Hand Detected"
        current_time = time.time()

        if results.multi_hand_landmarks:
            hands_list = results.multi_hand_landmarks
            num_hands = len(hands_list)
            
            # Draw all hands
            for hand in hands_list:
                mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)
            
            gesture = self.detect_gesture(hands_list[0], num_hands)

            # -------------------------
            # STABLE SENTENCE BUILDING
            # -------------------------
            if gesture != self.last_gesture and current_time - self.last_time > 1.2:

                if gesture == "HELLO":
                    self.sentence = ["Hello"]

                elif gesture == "I":
                    self.sentence.append("I")

                elif gesture == "AM":
                    self.sentence.append("am")

                elif gesture == "INDIAN":
                    self.sentence.append("Indian")

                elif gesture == "HOW":
                    self.sentence = ["How are you?"]

                self.last_gesture = gesture
                self.last_time = current_time

            gesture_text = gesture

        # Display text
        cv2.putText(img, f"Gesture: {gesture_text}", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        cv2.putText(img, "Sentence: " + " ".join(self.sentence), (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,0), 2)

        return av.VideoFrame.from_ndarray(img, format="bgr24")

# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(
    page_title="GestureSense AI",
    page_icon="🤟",
    layout="wide"
)

st.title("🤟 GestureSense AI - ISL Demo System")

st.write("Perform ISL(Indian Sign Language) gestures and communicate.")

webrtc_streamer(
    key="camera",
    video_processor_factory=SignLanguageProcessor,
    media_stream_constraints={
        "video": True,
        "audio": False
    },
    async_processing=True
)