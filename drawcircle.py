import cv2

image=cv2.imread("image.jpg")

if image is None:
    print("Cannot load")

else:
    print("Image loaded")
    cv2.circle(image,center=(150,150),radius=50,color=(255,0,0),thickness=5)
    cv2.imshow("circle",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()