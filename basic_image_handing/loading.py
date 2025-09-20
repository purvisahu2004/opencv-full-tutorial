import cv2
image = cv2.imread("girl.png")
if image is not None:
    cv2.imshow("Image Showing", image) #open the window
    cv2.waitKey(0)
    cv2.destroyAllWindows() #close the window
else:
    print("could not load the image ")