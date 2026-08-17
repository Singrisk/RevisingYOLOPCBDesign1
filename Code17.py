import cv2

cap = cv2.VideoCapture(0)

if cap.isOpened():
    ret, frame = cap.read()

    if ret:
        bright = cv2.convertScaleAbs(frame, alpha=1.0, beta=50)

        cv2.imwrite('data/webcam_bright.jpg', bright)
        print('bright image saved')

    else:
        print('Could not read frame')

    cap.release()

else:
    print('Could not open webcam')