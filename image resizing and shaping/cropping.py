import cv2
image = cv2.imread("image resizing and shaping/ganeshji.png")
if image is not None:
    cropped = image[100:200 , 50:250]
    cv2.imshow("original",image)
    cv2.imshow("cropped" , cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("not cropped")
    