import cv2
image = cv2.imread("resized_output.png")

if image is None:
    print("Oops!Your image is not working")
else:
    print("Image loaded successfully")
    
    cv2.putText(image ,"Hello Python Programmers", (50,300), cv2.FONT_HERSHEY_COMPLEX_SMALL,1.2,(255,0,0),2)
    cv2.imshow("image focusing",image)
    cv2.waitKey(0)
  
    cv2.destroyAllWindows()