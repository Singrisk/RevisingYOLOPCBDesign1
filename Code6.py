import cv2

image = cv2.imread('data/jellyfish.jpg')

if image is not None:
    contrast = cv2.convertScaleAbs(image, alpha=1.5, beta=0)
    cv2.imwrite('data/jellyfish_contrast.jpg', contrast)
    print('Contrast image saved')

else:
    print('Image not found')