import cv2
path = r'Downloads/a_png_phto.png'
img = cv2.imread(path)
cv2.imshow('Original Image', img)
key = cv2.waitKey(10000)
if key == ord('g'):
    cv2.destroyAllWindows()
    gray_image = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    cv2.imshow('Gray Image', gray_image)
    cv2.waitKey(10000)
    cv2.destroyAllWindows()
elif key == ord('f'):
    cv2.destroyAllWindows()
else:
        cv2.destroyAllWindows()