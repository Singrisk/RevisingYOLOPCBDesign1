import cv2 

image = cv2.imread('data/jellyfish.jpg') 

if image is not None: 
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) 
    cv2.imwrite('data/grayscale_jellyfish.jpg', gray) 
    print('Grayscale image saved') 

else: 
    print('Image not found')