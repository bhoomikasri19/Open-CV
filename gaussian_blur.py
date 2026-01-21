import cv2

image=cv2.imread("image.jpg")

blur=cv2.GaussianBlur(image,(7,7),4)

cv2.imshow("original",image)
cv2.imshow("blur",blur)

cv2.waitKey(0)
cv2.destroyAllWindows()