import cv2
import matplotlib.pyplot as plt
image=cv2.imread("i2s/download (2).png")
b, g, r = cv2.split(image)      

eq_b=cv2.equalize

cv2.waitKey(0)
cv2.destroyAllWindows()