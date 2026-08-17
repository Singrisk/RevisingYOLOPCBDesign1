import cv2

cap = cv2.VideoCapture(0)

if cap.isOpened():
    ret, frame = cap.read()

    if ret:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        cv2.imwrite('data/webcam_gray.jpg', gray)
        print('grayscale image saved')

    else:
        print('Could not read frame')

    cap.release()

else:
    print('Could not open webcam')
