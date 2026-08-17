import numpy as np
import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    width = int(cap.get(3))
    height = int(cap.get(4))

    image = np.zeros(frame.shape, np.uint8)

    small = cv2.resize(frame, (width//2, height//2))

    blue = small.copy()
    blue[:, :, 1] = 0
    blue[:, :, 2] = 0

    green = small.copy()
    green[:, :, 0] = 0
    green[:, :, 2] = 0

    red = small.copy()
    red[:, :, 0] = 0
    red[:, :, 1] = 0

    image[:height//2, :width//2] = small
    image[:height//2, width//2:] = blue
    image[height//2:, :width//2] = green
    image[height//2:, width//2:] = red

    cv2.imshow('frame', image)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()