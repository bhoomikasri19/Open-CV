import cv2

image=cv2.imread("image.jpg",cv2.IMREAD_GRAYSCALE)

edges=cv2.Canny(image,50,150)
cv2.imshow("original",image)
cv2.imshow("Edges",edges)
cv2.waitKey(0)
cv2.destroyAllWindows()