import cv2

image = cv2.imread('data/jellyfish.jpg')

if image is not None:
    tag = image[50:120, 100:170]
    h, w = tag.shape[:2]

    text = f'ROI: {w}x{h}'
    cv2.putText(image, text, (20, 40), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                1, (0, 255, 0), 2)

    cv2.imwrite('data/jellyfish_ROI.jpg', image)
    print('ROI image saved')

else:
    print('Image not found')