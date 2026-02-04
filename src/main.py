import cv2
import time
import pyautogui
import time

prev_fps_time = time.time()
fps = 0


from src.hand_tracker import HandTracker
from src.gesture_mapper import (
    fingers_up,
    is_left_click,
    is_right_click,
    distance
)
from src.system_control import (
    move_cursor,
    left_click,
    right_click,
    scroll,
    volume_up,
    volume_down
)

# Camera setup (optimized)
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

tracker = HandTracker()

# State variables
click_cooldown = 0
dragging = False

gesture_hold = {
    "left": 0,
    "right": 0,
    "scroll": 0
}

HOLD_THRESHOLD = 6

# FPS control
FPS_LIMIT = 30
prev_time = 0

while True:
    curr_time = time.time()
    if curr_time - prev_time < 1 / FPS_LIMIT:
        continue
    prev_time = curr_time

    success, frame = cap.read()
    if not success:
        continue

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    landmarks = tracker.get_landmarks(frame)

    if landmarks:
        finger_state = fingers_up(landmarks)

        # Cursor control (index finger)
        x, y = landmarks[8][1], landmarks[8][2]
        move_cursor(x, y, w, h)

        # LEFT CLICK (pinch thumb + index)
        if is_left_click(landmarks):
            gesture_hold["left"] += 1
            if gesture_hold["left"] > HOLD_THRESHOLD and click_cooldown == 0:
                left_click()
                click_cooldown = 25
                gesture_hold["left"] = 0
        else:
            gesture_hold["left"] = 0

        # RIGHT CLICK (thumb + middle)
        if is_right_click(landmarks):
            gesture_hold["right"] += 1
            if gesture_hold["right"] > HOLD_THRESHOLD and click_cooldown == 0:
                right_click()
                click_cooldown = 30
                gesture_hold["right"] = 0
        else:
            gesture_hold["right"] = 0

        # DRAG (closed fist)
        if finger_state == [False, False, False, False, False]:
            if not dragging:
                pyautogui.mouseDown()
                dragging = True
        else:
            if dragging:
                pyautogui.mouseUp()
                dragging = False

        # SCROLL (index + middle)
        if finger_state == [False, True, True, False, False]:
            gesture_hold["scroll"] += 1
            if gesture_hold["scroll"] > HOLD_THRESHOLD:
                scroll(-30)
        else:
            gesture_hold["scroll"] = 0

        # VOLUME CONTROL (pinch distance)
        pinch_len = distance(landmarks[4], landmarks[8])
        if pinch_len < 25:
            volume_down()
        elif pinch_len > 90:
            volume_up()

    if click_cooldown > 0:
        click_cooldown -= 1
        
    current_time = time.time()
    fps = int(1 / (current_time - prev_fps_time))
    prev_fps_time = current_time

    cv2.putText(
    frame,
    f"FPS: {fps}",
    (20, 80),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.8,
    (255, 0, 0),
    2
)

    cv2.imshow("Gesture Control System", frame)
    

    if cv2.waitKey(1) & 0xFF == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()
