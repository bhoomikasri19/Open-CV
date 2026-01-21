import cv2

image=cv2.imread("image.jpg")

if image is None:
    print("Cannot load")
else:
    print("Image loaded")
    cv2.putText(image,"Hello python",(50,300),cv2.FONT_HERSHEY_SIMPLEX,1.2,color=(0,255,255),thickness=3)
    cv2.imshow("text",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()