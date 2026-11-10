import cv2
image = cv2.imread("visage.png.webp")
if image is None:
    print("erreur :visage.png.webp introuvable")
else:
    cv2.imshow("mon image",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()