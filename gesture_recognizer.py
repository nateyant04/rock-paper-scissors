import mediapipe as mp
import cv2
import time

model_path = "models/gesture_recognizer.task"

#creating shorter names for existing mediapipe classes
BaseOptions = mp.tasks.BaseOptions
GestureRecognizer = mp.tasks.vision.GestureRecognizer
GestureRecognizerOptions = mp.tasks.vision.GestureRecognizerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

#configuring the gesture recognizer
options = GestureRecognizerOptions (
    #specifies which pretrained AI model the recognizer should load
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=VisionRunningMode.VIDEO,#specifing input type for the AI model
    num_hands=1,#maximum number of hands the recognizer should detect
)
#creates Recognizer using options configuration and loads the model into memory
recognizer = GestureRecognizer.create_from_options(options)

def recognize_gesture(frame):
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)#CV2 BGR frame into a MediaPipe RGB frame
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
    timestamp = int(time.monotonic() * 1000)
    result = recognizer.recognize_for_video(mp_image, timestamp)
    return result

def recognize_gesture_print(frame):
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)#CV2 BGR frame into a MediaPipe RGB frame
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
    timestamp = int(time.monotonic() * 1000)
    result = recognizer.recognize_for_video(mp_image, timestamp)
    if result.hand_landmarks:
        for hand_landmarks in result.hand_landmarks:
            for i, landmark in enumerate(hand_landmarks):
                x = int(landmark.x * frame.shape[1])
                y = int(landmark.y * frame.shape[0])
                print(f"Landmark {i}: x={x}, y={y}")


def draw_landmarks(frame, result):
    if result.hand_landmarks:
        for hand_landmarks in result.hand_landmarks:
            for landmark in hand_landmarks:
                x = int(landmark.x * frame.shape[1])
                y = int(landmark.y * frame.shape[0])
                cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)
    return frame
def is_one_finger_up(rf):
    if rf.hand_landmarks:
        hand = rf.hand_landmarks[0]
        if is_pinky_down(rf) and not is_ring_finger_up(rf) and not is_middle_finger_up(rf) and is_index_finger_up(rf):
            return True
        return False

def is_two_fingers_up(rf):
    if rf.hand_landmarks:
        hand = rf.hand_landmarks[0]
        if is_pinky_down(rf) and not is_ring_finger_up(rf) and is_middle_finger_up(rf) and is_index_finger_up(rf):
            return True
        return False

def is_three_fingers_up(rf):
    if rf.hand_landmarks:
        hand = rf.hand_landmarks[0]
        if is_pinky_down(rf) and is_ring_finger_up(rf) and is_middle_finger_up(rf) and is_index_finger_up(rf):
            return True
        return False

def is_pinky_down(rf):
    hand = rf.hand_landmarks[0]
    if hand[20].y > hand[18].y:
        return True
    return False

def is_ring_finger_up(rf):
    hand = rf.hand_landmarks[0]
    if hand[16].y < hand[15].y:
        return True
    return False

def is_middle_finger_up(rf):
    hand = rf.hand_landmarks[0]
    if hand[12].y < hand[11].y:
        return True
    return False

def is_index_finger_up(rf):
    hand = rf.hand_landmarks[0]
    if hand[8].y < hand[7].y:
        return True
    return False


def get_gesture_label(frame):
    result = recognize_gesture(frame)
    if result.gestures:
        return result.gestures[0][0].category_name
    return None
