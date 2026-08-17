import cv2

cap = cv2.VideoCapture(0)

if cap.isOpened():
    ret, frame = cap.read()

    if ret:
        negative = 255 - frame

        cv2.imwrite('data/webcam_negative.jpg', negative)
        print('negative image saved')

    else:
        print('Could not read frame')

    cap.release()

else:
    print('Could not open webcam')
