import cv2

img = cv2.imread(r'Downloads/blank_image.png')
cv2.line(img, pt1= (20, 10), pt2= (20,100), color=(255,0,255), thickness= 10, lineType=cv2.LINE_AA)

cv2.rectangle(img, pt1 = (50, 10), pt2= (100,100), color= (0, 255, 0), thickness= -1)
cv2.ellipse(img, (70, 70), (50, 30), 0, 0, 360, (0, 0, 255), -1, cv2.LINE_8)

cv2.imshow('Blank page', img)

cv2.waitKey(10000)
cv2.destroyAllWindows()
