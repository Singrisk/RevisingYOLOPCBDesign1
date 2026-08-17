import cv2

cap = cv2.VideoCapture(0)

if cap.isOpened():
    ret, frame = cap.read()

    if ret:
        cv2.rectangle(frame, (200, 100), (500, 300), (0, 255, 0), 2)

        cv2.imwrite('data/webcam_rectangle.jpg', frame)
        print('rectangle image saved')

    else:
        print('Could not read frame')

    cap.release()

else:
    print('Could not open webcam')