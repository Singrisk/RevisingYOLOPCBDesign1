import numpy as np
import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    width = int(cap.get(3))
    height = int(cap.get(4))

    image = np.zeros(frame.shape, np.uint8)

    center = frame[height//4:3*height//4, 
                   width//4:3*width//4]

    zoom = cv2.resize(center, (width//2, height//2))

    image[:height//2, :width//2] = zoom
    image[:height//2, width//2:] = zoom
    image[height//2:, :width//2] = zoom
    image[height//2:, width//2:] = zoom

    cv2.imshow('frame', image)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
