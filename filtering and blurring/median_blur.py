import cv2
image = cv2.imread("filtering and blurring\mynature.jpg")
blurred= cv2.medianBlur(image , 11)
cv2.imshow("original",image)
cv2.imshow("clean  image" , blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()
