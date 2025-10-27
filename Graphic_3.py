import cv2
path = r'Downloads/a_png_phto.png'
img = cv2.imread(path)
cv2.imshow('Original Image', img)
key = cv2.waitKey(0)
if key == ord('s'):
    gray_img = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    cv2.imwrite(r'Downloads/Gray_phto.png', gray_img)
    cv2.destroyAllWindows()
elif key == ord('f'):
    cv2.destroyAllWindows()