import cv2

path=input("Enter the location of the image you want to load")
image=cv2.imread(path)

if image is not None:
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    print("Do you want to show the image or save the image\n if you want to show the image press 1 \n to save the image press 2")
    choice=int(input("Enter your choices:"))
    if choice==1:
        name=input("enter window name:")
        cv2.imshow(name,image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    elif choice==2:
        name=input("Enter the file name you want the image to be saved as(with extension)")
        saving=cv2.imwrite(name,gray)
        if saving is not None:
            print("success")
        else:
            print("failed")
else:
    print("could not load image")
    
