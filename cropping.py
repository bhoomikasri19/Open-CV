import cv2

image=cv2.imread("image.jpg")

if image is not None:
    cropped=image[100:200,50:150]

    cv2.imshow("cropped image",cropped)
    cv2.imshow("original image",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows() 