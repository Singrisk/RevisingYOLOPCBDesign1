import cv2

image = cv2.imread('data/jellyfish.jpg')

if image is not None:
    # Without .copy(), one region may get overwritten 
    # before the swap completes.
    part1 = image[0:267, 0:200].copy()
    part2 = image[0:267, 200:400].copy()

    image[0:267, 0:200] = part2
    image[0:267, 200:400] = part1

    cv2.imwrite('data/jellyfish_swapped.jpg', image)
    print('swapped image saved')

else:
    print('Image not found')