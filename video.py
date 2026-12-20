import cv2
import numpy as np
import sys
from scan import make_mask, draw_boxes, find_boxes

Video_path = "C:\\Users\\MrBox\\Videos\\NVIDIA\\Desktop\\test1.mp4"

cv2.namedWindow("result", cv2.WINDOW_NORMAL)

cap = cv2.VideoCapture(Video_path)
if cap.isOpened() == False:
    sys.exit("Faild to open")

while True:
    ok, frame = cap.read()
    if not ok:
        break   

    mask = make_mask(frame)
    boxes = find_boxes(mask, 4)
    draw_boxes(frame, boxes)

    cv2.imshow("result", frame)

    if  cv2.waitKey(1) & 0xff == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
