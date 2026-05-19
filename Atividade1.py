import cv2
import numpy as np

img = cv2.imread('ifma-caxias.jpg')
img_res = img.copy()

rows, cols = img.shape[:2]

angle = 0
center_x = cols // 2
center_y = rows // 2

def define_center(event, x, y, flags, params):
    if event == cv2.EVENT_LBUTTONDOWN:
        global angle, center_x, center_y, img_res, img
        angle = 0
        center_x = x
        center_y = y
        img_res = img.copy()
        cv2.circle(img_res, (center_x, center_y), 5, (0, 0, 255), -1)
        cv2.imshow('Tarefa', img_res)

cv2.namedWindow('Tarefa')
cv2.setMouseCallback('Tarefa', define_center)

while(1):
    if angle > 360: 
        angle = 0
    
    cv2.imshow('Tarefa', img_res)

    k = cv2.waitKey(0)
    if k == 27:
        break
    elif k == ord('r'):
        angle += 5
        M = cv2.getRotationMatrix2D((center_x, center_y), angle, 1.0)
        img_res = cv2.warpAffine(img, M, (cols, rows))
        cv2.circle(img_res, (center_x, center_y), 5, (0, 0, 255), -1)
    
cv2.destroyAllWindows()