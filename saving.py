import cv2

image = cv2.imread("/Users/bhoomikasrivastava19/Documents/open cv/image.jpg")

if image is not None:
    success = cv2.imwrite("output.jpg", image)
    if success:
        print("Image saved successfully as output.jpg")
    else:
        print("Image could not be saved")
else:
    print("Error could not load image")