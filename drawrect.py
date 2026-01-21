import cv2

image=cv2.imread("image.jpg")

if image is None:
    print("Your image cannot be loaded")
else:
    print('image loaded')
    pt2=(50,50)
    pt1=(250,250)
    color=(0,0,255)
    thickness=3
    cv2.rectangle(image,pt1,pt2,color,thickness)
    cv2.imshow("image focusing rect",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()