import cv2

image = cv2.imread('data/jellyfish.jpg') 

if image is not None:
    cropped = image[100:300, 150:350] 
    cv2.imwrite('data/jellyfish_cropped.jpg', cropped)
    print('Cropped image saved') 

else:
    print('Image not found')