import cv2

image = cv2.imread('data/jellyfish.jpg')

if image is not None:
    blurred = cv2.GaussianBlur(image, (15, 15), 0)
    cv2.imwrite('data/jellyfish_blurred.jpg', blurred)
    print('Blurred image saved')

else:
    print('Image not found')