import cv2 as cv
import time

# Load Cascades
face_cascade = cv.CascadeClassifier(
    cv.data.haarcascades + "haarcascade_frontalface_default.xml"
)
smile_cascade = cv.CascadeClassifier(
    cv.data.haarcascades + "haarcascade_smile.xml"
)

if face_cascade.empty() or smile_cascade.empty():
    print("Error: Could not load Haar cascade files.")
    return

video_cap = cv.VideoCapture(0)
if not video_cap.isOpened():
    print("Error: Could not open webcam.")
    return

video_cap.set(cv.CAP_PROP_FRAME_WIDTH, 1280)
video_cap.set(cv.CAP_PROP_FRAME_HEIGHT, 720)

previous_time = 0
snapshot_count = 0

while True:
    result, frame = video_cap.read()
    if not result:
        break

    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

    # Detect Faces
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=6,
        minSize=(120, 120)
    )

    cv.putText(frame, f"Faces: {len(faces)}", (20, 40),
                cv.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

    for i, (x, y, w, h) in enumerate(faces):
        # Draw Face Rectangle
        cv.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        cv.putText(frame, f"Face {i + 1}", (x, y - 10),
                    cv.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

        # --------------------------------------------------
        # 1. STRICT MOUTH REGION CROP
        # --------------------------------------------------
        # Crop lower 35% of face vertically, trim 20% off left/right sides
        m_y1 = y + int(h * 0.65)
        m_y2 = y + int(h * 0.95)
        m_x1 = x + int(w * 0.20)
        m_x2 = x + int(w * 0.80)

        mouth_gray = gray[m_y1:m_y2, m_x1:m_x2]
        mouth_color = frame[m_y1:m_y2, m_x1:m_x2]

        if mouth_gray.size == 0:
            continue

        # --------------------------------------------------
        # 2. CONTRAST NORMALIZATION
        # --------------------------------------------------
        # Equalize histogram to eliminate ambient light false positives
        equalized_mouth = cv.equalizeHist(mouth_gray)

        # --------------------------------------------------
        # 3. PROPORTIONAL MINIMUM SIZE FILTERING
        # --------------------------------------------------
        # A real smile must span at least 35% of face width in the cropped ROI
        min_smile_w = int(w * 0.35)
        min_smile_h = int(h * 0.15)

        smiles = smile_cascade.detectMultiScale(
            equalized_mouth,
            scaleFactor=1.1,
            minNeighbors=28,  # Requires 28 overlapping detections to confirm smile
            minSize=(min_smile_w, min_smile_h)
        )

        # --------------------------------------------------
        # 4. DRAW RESULTS
        # --------------------------------------------------
        if len(smiles) > 0:
            cv.putText(frame, "SMILING", (x, y + h + 35),
                        cv.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
            for (sx, sy, sw, sh) in smiles:
                cv.rectangle(mouth_color, (sx, sy), (sx + sw, sy + sh), (0, 255, 0), 2)
        else:
            cv.putText(frame, "NOT SMILING", (x, y + h + 35),
                        cv.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    # Calculate FPS
    current_time = time.time()
    fps = 1 / (current_time - previous_time) if previous_time != 0 else 0
    previous_time = current_time

    cv.putText(frame, f"FPS: {int(fps)}", (20, 80),
                cv.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    cv.putText(frame, "S: Save | Q: Quit", (20, 120),
                cv.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    cv.imshow("Real-Time Face and Smile Detection", frame)

    key = cv.waitKey(1) & 0xFF
    if key == ord("s"):
        filename = f"snapshot_{snapshot_count}.jpg"
        cv.imwrite(filename, frame)
        print(f"Snapshot saved: {filename}")
        snapshot_count += 1
    elif key == ord("q"):
        break

video_cap.release()
cv.destroyAllWindows()
