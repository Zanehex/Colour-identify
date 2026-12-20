import cv2
import numpy as np
import sys
from scan import make_mask, draw_boxes, find_boxes

path = "C:\\ALL MY STUFF\\Projects\\Python\\assets\\images\\images.png"

# Grab the image and check if it return none, 
img = cv2.imread(path)
if img is None:
    sys.exit("Could not load image at path:" + path)

mask = make_mask(img)
boxes = find_boxes(mask, 4)
draw_boxes(image=img, boxes=boxes,)

cv2.namedWindow("result", cv2.WINDOW_NORMAL)
cv2.imshow("result", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

