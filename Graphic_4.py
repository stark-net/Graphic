import cv2
path = r'Downloads/a_png_phto.png'
img = cv2.imread(path)
(w, h) = img.shape[:2]
scale = 1.0
center = (w / 2, h / 2)
user_input = int(input('Enter the angle do you prefer:\t'))
if user_input == 30:
    M = cv2.getRotationMatrix2D(center, 30, scale)
    rotated_image = cv2.warpAffine(img, M, (w, h))
    gray_image = cv2.cvtColor(rotated_image, cv2.COLOR_BGR2GRAY)
    cv2.imshow('Rotated Gray Image', gray_image)
elif user_input == 60:
    M = cv2.getRotationMatrix2D(center, 60, scale)
    rotated_image = cv2.warpAffine(img, M, (w, h))
    resized_image = cv2.resize(rotated_image, (300,600))
    cv2.imshow('Rotated And Resized Image', resized_image)
elif user_input == 180:
    rotated_image = cv2.rotate(img, cv2.ROTATE_180)
    cv2.imshow('180 degree rotatation', img)
else:
    M = cv2.getRotationMatrix2D(center, user_input, scale)
    rotated_image = cv2.warpAffine(img, M, (w, h))
    cv2.imshow('Just Rotated Image', rotated_image)

key = cv2.waitKey(10000)
if key == ord('f'):
    cv2.destroyAllWindows()    
else:
    cv2.destroyAllWindows() 