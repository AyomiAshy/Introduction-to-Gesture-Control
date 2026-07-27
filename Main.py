import cv2
import numpy as np
#turn on the webcam
cam=cv2.VideoCapture(0)
if not cam.isOpened():
    print("Cannot turn on webcam")
    exit()
while True:
    #read the webcam frame by frame
    success,frame=cam.read()
    if not success:
        print("Could not be able to read the webcam")
        break
    #convert the im
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    #define the skin colors
    lower_skin=np.array([0,20,70],dtype=np.uint8)
    upper_skin=np.array([20,255,255],dtype=np.uint8)
    #create a mask to detect the skin color
    mask=cv2.inRange(hsv,lower_skin,upper_skin)
    #apply the mask on the frames
    result=cv2.bitwise_and(frame,frame,mask=mask)
    #find the contours/outlines
    contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if countours:
        # Draw the contours
        max_contour=max(contours,key=cv2.contourArea)# Maximum area detected
        if cv2.contourArea(max_contour)>500: # Ignore small areas
            #Draw a bounding box
            x,y,h,w=cv2.boundingRect(max_contour)
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,255),2)
            # Center- for tracking
            center_x=int(x+w/2)
            center_y=int(h+y/2)
            cv2.circle(frame,(center_x,center_y),5,(255,255,255),-1)
    # Output
    cv2.imshow("Detected hand",result)
    if cv2.waitkey(1)&0xFF==ord('q'):
        break
cam.release()
cv2.destroyAllWindows()