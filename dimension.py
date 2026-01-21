import cv2

image=cv2.imread('image.jpg')

if image is not None:
    h,w,c=image.shape
    print(f"image loaded:\n Height:{h}\n Width:{w},\n Channel:{c}")
else:
    print("Could not load image")