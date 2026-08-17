import cv2 

image = cv2.imread('data/jellyfish.jpg') 

if image is not None:
    cv2.rectangle(image, (50, 50), (250, 250), (0, 255, 0), 3)
    cv2.putText(image, 'Jellyfish', (60, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2) 
    cv2.imwrite('data/marked_jellyfish.jpg', image) 
    print('Rectangle and text added') 

else: 
    print('Image not found')