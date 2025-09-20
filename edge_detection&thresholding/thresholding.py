import cv2
img = cv2.imread("resized_white.jpg")
ret , thresh_img = cv2.threshold(img , 120 , 255 , cv2.THRESH_BINARY)
cv2.imshow("original image", img)
cv2.imshow("threshold",thresh_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
