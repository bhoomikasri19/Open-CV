import cv2

image=cv2.imread("image.jpg",cv2.IMREAD_GRAYSCALE)
ret,thres=cv2.threshold(image,120,255,cv2.THRESH_BINARY)

cv2.imshow("original",image)
cv2.imshow("threshold",thres)
cv2.waitKey(0)
cv2.destroyAllWindows()
