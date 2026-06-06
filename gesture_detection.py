import math


class GestureDetector:

    FINGER_TIPS = [8, 12, 16, 20]
    FINGER_PIPS = [6, 10, 14, 18]

    NEUTRAL_ANGLE_LEFT = 130
    NEUTRAL_ANGLE_RIGHT = 45
    TILT_THRESHOLD = 40

    def get_finger_states(self, landmarks):
        states = []
        for tip, pip in zip(self.FINGER_TIPS, self.FINGER_PIPS):
            states.append(landmarks[tip].y < landmarks[pip].y)
        return states

    def get_hand_angle(self, landmarks):
        x1, y1 = landmarks[8].x, landmarks[8].y
        x2, y2 = landmarks[12].x, landmarks[12].y
        angle = math.degrees(math.atan2(y1 - y2, x2 - x1))
        if angle < 0:
            angle += 360
        return angle

    def detect_static(self, landmarks, hand="Left"):
        fingers = self.get_finger_states(landmarks)
        index, middle, ring, pinky = fingers

        if index and middle and ring and pinky:
            return "OPEN_PALM"

        if index and not middle and not ring and not pinky:
            return "ONE_FINGER"

        if index and middle and ring and not pinky:
            return "THREE_FINGERS"

        if index and middle and not ring and not pinky:
            angle = self.get_hand_angle(landmarks)
            #to check the finger angle for the neutral angle calculation: 
            #print(f"hand: {hand}, angle: {angle:.1f}")

            if hand == "Right":
                if angle > 300 or angle < (self.NEUTRAL_ANGLE_RIGHT - self.TILT_THRESHOLD):
                    return "SWIPE_RIGHT"
                if self.NEUTRAL_ANGLE_RIGHT + self.TILT_THRESHOLD < angle < 300:
                    return "SWIPE_LEFT"
            else:
                neutral = self.NEUTRAL_ANGLE_LEFT
                if angle < (neutral - self.TILT_THRESHOLD):
                    return "SWIPE_RIGHT"
                if angle > (neutral + self.TILT_THRESHOLD):
                    return "SWIPE_LEFT"

            return "TWO_FINGERS"

        return None

    def detect(self, landmarks, hand="Left"):
        return self.detect_static(landmarks, hand)