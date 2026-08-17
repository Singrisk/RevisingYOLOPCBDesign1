import cv2

cap = cv2.VideoCapture(0)

if cap.isOpened():
    ret, frame = cap.read()

    if ret:
        flipped = cv2.flip(frame, 1)

        cv2.imwrite('data/webcam_flipped.jpg', flipped)
        print('flipped image saved')

    else:
        print('Could not read frame')

    cap.release()

else:
    print('Could not open webcam')
