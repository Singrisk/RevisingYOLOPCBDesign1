import cv2
import numpy as np

cap = cv2.VideoCapture(0)

if cap.isOpened():
    ret, frame = cap.read()

    if ret:
        image = np.zeros(frame.shape, np.uint8)

        cv2.imwrite('data/webcam_gray.jpg', image) 
        print('Blank image saved') 

    else: 
        print('Could not read frame')

    cap.release()

else:
    print('Could not open webcam')