from math import *
import cv2
import numpy as np

img = cv2.imread('ifma-caxias.jpg')

rows, cols = img.shape[:2]

angle = 0
cosR = cos(radians(angle))
sinR = sin(radians(angle))
R = [[cosR, sinR], [-sinR, cosR]]

def rotacaoDireta():
    res = np.zeros(img.shape, np.uint8)
    cx, cy = cols // 2, rows // 2
    
    for y in range(rows):
        for x in range(cols):
            xc = x - cx
            yc = y - cy
            
            nx = int(round(xc * R[0][0] + yc * R[0][1])) + cx
            ny = int(round(xc * R[1][0] + yc * R[1][1])) + cy
            
            if 0 <= nx < cols and 0 <= ny < rows:
                res[ny, nx] = img[y, x]
                
    return res

def rotacaoInversa():
    res = np.zeros(img.shape, np.uint8)
    cx, cy = cols // 2, rows // 2
    
    R_mat = np.array(R)
    R_inv = np.linalg.inv(R_mat)
    
    for y in range(rows):
        for x in range(cols):
            xc = x - cx
            yc = y - cy
            
            nx = int(round(xc * R_inv[0][0] + yc * R_inv[0][1])) + cx
            ny = int(round(xc * R_inv[1][0] + yc * R_inv[1][1])) + cy
            
            if 0 <= nx < cols and 0 <= ny < rows:
                res[y, x] = img[ny, nx]
                
    return res
    
resInv = rotacaoInversa()
resDir = rotacaoDireta()

while(1):
    if angle > 360: 
        angle = 0
    
    cv2.imshow('Direta', resDir)
    cv2.imshow('Inversa', resInv)

    k = cv2.waitKey(20)
    if k == 27:
        break
    elif k == ord('r'):
        angle += 5
        cosR = cos(radians(angle))
        sinR = sin(radians(angle))
        R = [[cosR, sinR], [-sinR, cosR]]

        resInv = rotacaoInversa()
        resDir = rotacaoDireta()

cv2.destroyAllWindows()