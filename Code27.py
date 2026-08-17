import cv2

# Open webcam
cap = cv2.VideoCapture(0)

# Load face and nose cascades
face_cascade = cv2.CascadeClassifier('cascades/haarcascade_frontalface_default.xml')
nose_cascade = cv2.CascadeClassifier('cascades/haarcascade_mcs_nose.xml')

# 1. Verify cascade files exist before running
if face_cascade.empty() or nose_cascade.empty():
    print("Error: Could not load cascade classifiers. Check file paths.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 2. Adjusted scaleFactor to 1.1 for better detection accuracy
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(100, 100))

    for (x, y, w, h) in faces:
        # Draw face rectangle
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        # 3. Restrict nose search to the middle vertical band of the face ROI
        # Noses are located roughly between 30% and 75% of face height
        nose_y_start = int(h * 0.3)
        nose_y_end = int(h * 0.75)

        roi_gray_nose = gray[y + nose_y_start : y + nose_y_end, x : x + w]
        roi_color_nose = frame[y + nose_y_start : y + nose_y_end, x : x + w]

        noses = nose_cascade.detectMultiScale(roi_gray_nose, scaleFactor=1.1, minNeighbors=6)

        for (nx, ny, nw, nh) in noses:
            cv2.rectangle(roi_color_nose, (nx, ny), (nx + nw, ny + nh), (0, 255, 0), 2)

    # 4. Moved imshow and waitKey outside the for-loop to run every frame
    cv2.imshow('Face and Nose Detection', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()