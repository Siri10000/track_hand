import cv2
import mediapipe as mp

vid = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence = 0.8, min_tracking_confidence = 0.5)

def draw_hand_landmarks(img, hand_landmarks):
    if(hand_landmarks):
        print("Detected")
        cv2.putText(img, "Detected", (100,100), cv2.FONT_HERSHEY_COMPLEX, 3, (255,0,0))
        for landmarks in hand_landmarks:
            # mp_drawing.draw_landmarks(img, landmarks, mp_hands.HAND_CONNECTIONS)
            mp_drawing.draw_landmarks(img, landmarks, mp_hands.HAND_CONNECTIONS)

while True:
    ret,img = vid.read()
    img = cv2.flip(img, 1)
    # Detect hand landmarks
    results = hands.process(img)

    # Get landmark position from the results
    hand_landmarks = results.multi_hand_landmarks
    draw_hand_landmarks(img, hand_landmarks)

    cv2.imshow("Count Fingers", img)
    if(cv2.waitKey(25) == 32):
        break

# vid.release()
# cv2.destroyAllWindows() 