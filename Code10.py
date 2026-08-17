import cv2

image = cv2.imread('data/jellyfish.jpg')

if image is not None:
    tag = image[0:267,0:200].copy()
    image[0:267, 0:200] = (0, 0, 0)
    image[0:267, 200:400] = tag

    cv2.imwrite('data/jellyfish_moved.jpg', image)
    print('moved image saved')

else:
    print('Image not found')