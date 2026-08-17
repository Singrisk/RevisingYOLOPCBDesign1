import cv2

cap = cv2.VideoCapture(0)

if cap.isOpened():
    ret, frame = cap.read()

    if ret:
        blurred = cv2.GaussianBlur(frame, (25, 25), 0)

        cv2.imwrite('data/webcam_blur.jpg', blurred)
        print('blurred image saved')

    else:
        print('Could not read frame')

    cap.release()

else:
    print('Could not open webcam')
