import cv2

image = cv2.imread('data/jellyfish.jpg') 

if image is not None: 
    resized = cv2.resize(image, (400, 400)) 
    cv2.imwrite('data/jellyfish_resized.jpg', resized) 
    print('Resized image saved') 

else: 
    print('Image not found')