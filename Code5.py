import cv2

image = cv2.imread('data/jellyfish.jpg')

if image is not None:
    brightness = cv2.convertScaleAbs(image, alpha=1.0, beta=50)
    cv2.imwrite('data/jellyfish_brightness.jpg', brightness)
    print('Brightness image saved')

else:
    print('Image not found')
