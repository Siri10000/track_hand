import cv2
import numpy as np

# img = cv2.imread("butterfly.jpg")
# # cv2.imshow("Butterfly", img)
# gray_image = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
# # cv2.imshow("Grayscale", gray_image)



# black = np.zeros([600,600])
# print(black[200:400,200:400])
# black[200:400,200:400] = 1
# print(black)

# texttoshow = "I love coding"
# cv2.putText(black, texttoshow, (20,200), fontFace = cv2.FONT_HERSHEY_COMPLEX, fontScale = 1, color = (125,125,125))

# cv2.imshow("Black", black)



# cv2.waitKey(0)

# print(img)

# Move the rocket to a different position and write text in red

img_rocket = cv2.imread("poster.jpg")

rocket_1 = img_rocket[120:400, 390:500]
# print(rocket_1)
rocket_2 = img_rocket[50:330, 520:630]
img_rocket[50:330, 520:630] = rocket_1

red_text = "Anish"
cv2.putText(img_rocket, red_text, (100,100), fontFace = cv2.FONT_HERSHEY_TRIPLEX, fontScale = 3, color = (0,0,255))
# print(img_rocket)
cv2.imshow("Rocket", img_rocket)



cv2.waitKey(0)
