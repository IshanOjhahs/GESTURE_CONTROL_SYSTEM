import math


def fingers_up(landmarks):
    fingers = []

    # Thumb
    fingers.append(landmarks[4][1] > landmarks[3][1])

    # Index, Middle, Ring, Pinky
    tips = [8, 12, 16, 20]
    for tip in tips:
        fingers.append(landmarks[tip][2] < landmarks[tip - 2][2])

    return fingers


def distance(p1, p2):
    return math.hypot(p2[1] - p1[1], p2[2] - p1[2])


def is_left_click(landmarks, threshold=30):
    return distance(landmarks[4], landmarks[8]) < threshold


def is_right_click(landmarks, threshold=30):
    return distance(landmarks[4], landmarks[12]) < threshold
