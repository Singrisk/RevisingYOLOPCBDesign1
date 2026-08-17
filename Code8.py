import cv2

image = cv2.imread('data/jellyfish.jpg')

if image is not None:
    split = image[0:267, 170:360]
    image[0:267, 0:190] = split

    cv2.imwrite('data/jellyfish_split.jpg', image)
    print('split image saved')

else:
    print('Image not found')