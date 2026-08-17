import numpy as np
import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    width = int(cap.get(3))
    height = int(cap.get(4))

    image = frame.copy()

    small = cv2.resize(frame, (160, 120))

    image[10:130, 10:170] = small
    image[10:130, width-170:width-10] = small
    image[height-130:height-10, 10:170] = small
    image[height-130:height-10, width-170:width-10] = small

    cv2.imshow('frame', image)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
