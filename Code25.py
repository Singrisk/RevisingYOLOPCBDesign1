import numpy as np
import cv2

img = cv2.imread('data/ludo_board.jpg')

if img is not None:
    img = cv2.resize(img, (0, 0), fx=0.75, fy=0.75)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    corners = cv2.goodFeaturesToTrack(gray, 120, 0.02, 12)

    if corners is not None:
        corners = corners.astype(int)
        points = []

        for corner in corners:
            x, y = corner.ravel()
            points.append((x, y))
            cv2.circle(img, (x, y), 5, (0, 0, 255), -1)

            for i in range(len(points)):
                for j in range(i + 1, len(points)):
                    x1, y1 = points[i]
                    x2, y2 = points[j]

                    distance = np.hypot(x2 - x1, y2 - y1)

                    if distance < 70:
                        color = tuple(int(v) for v in np.random.randint(0, 256, 3))

                        cv2.line(img, (x1, y1), (x2, y2), color, 1)

    cv2.imshow('Ludo Board Features', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

else:
    print('Image not found')