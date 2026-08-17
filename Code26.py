import cv2
import numpy as np

# Load images in grayscale
walrus = cv2.imread('data/walrus.jpg', cv2.IMREAD_GRAYSCALE)
tusk = cv2.imread('data/tusk.jpg', cv2.IMREAD_GRAYSCALE)

if walrus is None or tusk is None:
    print('Error: Could not find walrus.jpg or tusk.jpg')
    exit()

methods = [
    ('TM_CCOEFF', cv2.TM_CCOEFF),
    ('TM_CCOEFF_NORMED', cv2.TM_CCOEFF_NORMED),
    ('TM_CCORR', cv2.TM_CCORR),
    ('TM_CCORR_NORMED', cv2.TM_CCORR_NORMED),
    ('TM_SQDIFF', cv2.TM_SQDIFF),
    ('TM_SQDIFF_NORMED', cv2.TM_SQDIFF_NORMED)
]

# Scale factors to test (from 20% to 150% of the original tusk size)
scale_factors = np.linspace(0.01, 1.5, 20)

for method_name, method in methods:
    output = walrus.copy()
    is_sqdiff = method in (cv2.TM_SQDIFF, cv2.TM_SQDIFF_NORMED)

    best_score = float('inf') if is_sqdiff else float('-inf')
    best_loc = None
    best_label = ''
    best_size = (0, 0)  # Stores best (width, height)

    # Loop through scale factor range
    for scale in scale_factors:
        # Resize tusk template
        new_w = int(tusk.shape[1] * scale)
        new_h = int(tusk.shape[0] * scale)

        # Skip scales larger than the walrus image or too small to evaluate
        if new_h > walrus.shape[0] or new_w > walrus.shape[1] or new_w < 10 or new_h < 10:
            continue

        scaled_tusk = cv2.resize(tusk, (new_w, new_h))
        scaled_flipped = cv2.flip(scaled_tusk, -1)  # Horizontal flip

        templates = [('Original', scaled_tusk), ('Flipped', scaled_flipped)]

        for label, tmpl in templates:
            result = cv2.matchTemplate(walrus, tmpl, method)
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

            score = min_val if is_sqdiff else max_val
            loc = min_loc if is_sqdiff else max_loc

            # Track best match across all scales and orientations
            if (is_sqdiff and score < best_score) or (not is_sqdiff and score > best_score):
                best_score = score
                best_loc = loc
                best_label = label
                best_size = (new_w, new_h)

    # Draw bounding box for the best overall match
    if best_loc is not None:
        top_left = best_loc
        w, h = best_size
        bottom_right = (top_left[0] + w, top_left[1] + h)

        cv2.rectangle(output, top_left, bottom_right, 255, 3)

        text_y = max(25, top_left[1] - 10)
        cv2.putText(output, f'{best_label} ({w}x{h}px): {best_score:.2f}', 
                    (top_left[0], text_y), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, 255, 2)

    # Setup resizable window to fit screen automatically
    win_name = f'Method: {method_name}'
    cv2.namedWindow(win_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(win_name, 800, 600)  # Adjust 800x600 as needed
    
    cv2.imshow(win_name, output)
    cv2.waitKey(0)

cv2.destroyAllWindows()