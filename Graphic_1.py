import cv2
path = r"Downloads/a_png_phto.png"
img = cv2.imread(path)

(h, w) = img.shape[:2]
scale = 1.0
center = (w / 2, h / 2)
cv2.imshow('Original image', img)

k = cv2.waitKey(0)
if k == 113:   # char 'q'
    cv2.destroyAllWindows()
elif k == 114:  # char 'r'

    M = cv2.getRotationMatrix2D(center, 45, 1.0)
    rotated_image = cv2.warpAffine(img, M, (w, h))
    cv2.imshow('rotated image', rotated_image)
    cv2.waitKey(10000)
    cv2.destroyAllWindows()