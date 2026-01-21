import cv2

path=input("Enter your file location")
image=cv2.imread(path)


if image is None:
    print("Cannot load the file")
else:
    print("Press the suitable button \n To draw line:press 1 \n To draw circle:press 2 \n To draw rect:press 3 \n To write text:press 4")

    choice=int(input("Enter your choice:"))
    if choice==1:
        pt1=tuple(map(int,input("Enter pt1:(x1,y1)").split(",")))
        pt2=tuple(map(int,input("Enter pt2:(x2,y2)").split(",")))
        color=tuple(map(int,input("Enter color B,G,R:").split(",")))
        thickness=int(input("Enter thickness value:"))
        cv2.line(image,pt1,pt2,color,thickness)
        cv2.imshow("Draw line",image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    elif choice==2:
        center=tuple(map(int,input("Enter pt1:(x1,y1)").split(",")))
        radius=int(input("Enter radius value:"))
        color=tuple(map(int,input("Enter color B,G,R:").split(",")))
        thickness=int(input("Enter thickness value:"))
        cv2.circle(image,center,radius,color,thickness)
        cv2.imshow("Draw line",image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    elif choice==3:
        pt1=tuple(map(int,input("Enter pt1:(x1,y1)").split(",")))
        pt2=tuple(map(int,input("Enter pt2:(x2,y2)").split(",")))
        color=tuple(map(int,input("Enter color B,G,R:").split(",")))
        thickness=int(input("Enter thickness value:"))
        cv2.rectangle(image,pt1,pt2,color,thickness)
        cv2.imshow("Draw rect",image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    elif choice==4:
        text=input("Enter the text you want to write:")
        origin=tuple(map(int,input("Enter pt:(x,y)").split(",")))
        color=tuple(map(int,input("Enter color B,G,R:").split(",")))
        thickness=int(input("Enter thickness value:"))
        cv2.putText(image,text,origin,cv2.FONT_HERSHEY_SIMPLEX,1.2,color,thickness)
        cv2.imshow("text",image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("Select suitable option")
        



