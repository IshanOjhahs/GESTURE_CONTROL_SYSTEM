import pyautogui

screen_w, screen_h = pyautogui.size()

# Cursor smoothing
prev_x, prev_y = 0, 0
SMOOTHING = 0.25   # lower = smoother


def move_cursor(x, y, frame_w, frame_h):
    global prev_x, prev_y

    target_x = screen_w * (x / frame_w)
    target_y = screen_h * (y / frame_h)

    curr_x = prev_x + (target_x - prev_x) * SMOOTHING
    curr_y = prev_y + (target_y - prev_y) * SMOOTHING

    pyautogui.moveTo(curr_x, curr_y, _pause=False)

    prev_x, prev_y = curr_x, curr_y


def left_click():
    pyautogui.click()


def right_click():
    pyautogui.rightClick()


def scroll(amount):
    pyautogui.scroll(amount)


def volume_up():
    pyautogui.press("volumeup")


def volume_down():
    pyautogui.press("volumedown")
