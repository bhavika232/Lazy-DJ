import time
import cv2
import mediapipe as mp

from gesture_detection import GestureDetector
from spotify_controller import SpotifyController


COOLDOWN_SECONDS = 2.5

GESTURE_LABELS = {
    "OPEN_PALM": "Play / Pause",
    "ONE_FINGER": "Volume Up",
    "THREE_FINGERS": "Volume Down",
    "TWO_FINGERS": "Change Song",
    "SWIPE_RIGHT": "Next Track >>",
    "SWIPE_LEFT": "<< Previous Track",
}


def handle_gesture(gesture, spotify):
    if gesture == "OPEN_PALM":
        spotify.play_pause()
    elif gesture == "SWIPE_RIGHT":
        spotify.next_track()
    elif gesture == "SWIPE_LEFT":
        spotify.previous_track()
    elif gesture == "ONE_FINGER":
        spotify.volume_up()
    elif gesture == "THREE_FINGERS":
        spotify.volume_down()


def main():
    mp_hands = mp.solutions.hands
    mp_draw = mp.solutions.drawing_utils

    hands = mp_hands.Hands(
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.7,
    )

    detector = GestureDetector()
    spotify = SpotifyController()

    last_action_time = 0

    cap = cv2.VideoCapture(0)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        try:
            results = hands.process(rgb_frame)
        except Exception as e:
            print(f"MediaPipe error: {e}")
            break

        gesture = None

        if results.multi_hand_landmarks:
            for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                hand_label = handedness.classification[0].label
                gesture = detector.detect(hand_landmarks.landmark, hand_label)

        now = time.time()
        if gesture and (now - last_action_time) > COOLDOWN_SECONDS:
            handle_gesture(gesture, spotify)
            last_action_time = now

        label = GESTURE_LABELS.get(gesture, "No gesture")
        cv2.putText(frame, label, (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        volume = spotify.get_volume()
        if volume is not None:
            cv2.putText(frame, f"Volume: {volume}%", (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow("Hand Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()