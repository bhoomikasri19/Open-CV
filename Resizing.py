import cv2

image=cv2.imread("image.jpg")

if image is None:
    print("Image not found")

else:
    print("Image loaded")

    resized=cv2.resize(image,(300,300))
    cv2.imshow("Original image",image)
    cv2.imshow("Resized image",resized)
    cv2.imwrite("resized_output.jpg",resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    