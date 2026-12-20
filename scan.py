import cv2
import numpy as np
import sys


# Makes the BGR image HSV. Makes a mask highlighting blue
def make_mask(image):
    # BGR to HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    # mask
    lower = np.array([100, 80, 60], dtype=np.uint8)
    upper = np.array([130, 255, 255], dtype=np.uint8)
    mask = cv2.inRange(hsv, lower, upper)
    return mask

# Findes all the boxes that can be around the hunted colour withen the min area 
def find_boxes(mask, min_area):
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    boxes = []

    for contour in contours:
        area = cv2.contourArea(contour)
        if area < min_area:
            continue
        x, y, w, h = cv2.boundingRect(contour)
        boxes.append((x, y, w, h))
    return boxes

# draws the boxes 
def draw_boxes(image, boxes, colour=(0, 255, 0), thickness=2):
    for x, y, w, h in boxes:
        cv2.rectangle(image, (x, y), (x + w, y + h), color=colour, thickness=thickness)
