import cv2
import numpy as np
img = np.zeros( (900,900,3), np.uint8)
img[:]=0,0,0
for i in range (100):
    cv2.circle(img, center=(450+i, 450), radius=10+i, color=(150+i, 255+i, 0+i), thickness=5+i)
    cv2.circle(img, center=(50+i, 100), radius=10+i, color=(0+i, 255+i, 0+i), thickness=5+i)
    cv2.waitKey(40)
cv2.imshow("Anshika", img)
cv2.waitKey(0)