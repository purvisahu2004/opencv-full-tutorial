import cv2
import numpy as np
imag1 = np.zeros((300,300),dtype="uint8")
imag2 = np.zeros((300,300),dtype="uint8")
cv2.circle(imag1 , (150,150),100,255,-1)
cv2.rectangle(imag2 , (100,100),(250,250),255,-1)
bitwize_and = cv2.bitwise_and(imag1 , imag2)
bitwize_or = cv2.bitwise_or(imag1 , imag2)
bitwize_not = cv2.bitwise_not(imag1)

cv2.imshow("circle" , imag1)
cv2.imshow("rectangle ",imag2)
cv2.imshow("AND",bitwize_and)
cv2.imshow("OR",bitwize_or)
cv2.imshow("not" ,bitwize_not)
cv2.waitKey(0)
cv2.destroyAllWindows()
