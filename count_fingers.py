import cv2
import mediapipe as mp
from pynput.keyboard import Key,Controller
import time

keyboard = Controller()
vid = cv2.VideoCapture(0)
pinch = False
width = int(vid.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(vid.get(cv2.CAP_PROP_FRAME_HEIGHT))
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence = 0.8, min_tracking_confidence = 0.5)
tip_ids = [4,8,12,16,20]
state = "pause"

def draw_hand_landmarks(img, hand_landmarks):
    if(hand_landmarks):
        # print("Detected")
        # cv2.putText(img, "Detected", (100,100), cv2.FONT_HERSHEY_COMPLEX, 3, (255,0,0))
        for landmarks in hand_landmarks:
            # mp_drawing.draw_landmarks(img, landmarks, mp_hands.HAND_CONNECTIONS)
            mp_drawing.draw_landmarks(img, landmarks, mp_hands.HAND_CONNECTIONS)

def count_fingers(img, hand_landmarks, hand_No = 0):
    global state
    global width  
    global pinch 
    global height                                                              
    if(hand_landmarks):
        landmarks = hand_landmarks[hand_No].landmark
        # print(landmarks)
        fingers = []
        for i in tip_ids:
            finger_tip_y = landmarks[i].y
            finger_bottom_y = landmarks[i-2].y
            if(i!=4):
                if(finger_tip_y<finger_bottom_y):
                    fingers.append(1)
                    # print(f"Finger with id{i} is open")
                if(finger_tip_y>finger_bottom_y):
                    fingers.append(0)
                    # print(f"Finger with id{i} is closed")
            if(i==4):
                thumb_tip_x = landmarks[i].x
                thumb_bottom_x = landmarks[i-2].x
                thumb = ""
                if(thumb_tip_x>thumb_bottom_x):
                    # print("Thumb is closed")
                    thumb = "closed"
                else:
                    # print("Thumb is open")
                    thumb = "open"

        # Play or Pause a video
            total_fingers = fingers.count(1)
            if(total_fingers == 4):
                # print("state = play")
                state = "play"
                # keyboard.press(Key.space)
            if(total_fingers == 0 and state == "play"):                                                                                                                 
                # print("state = pause")
                state = "pause"                                                                                                                                                                                                      
                keyboard.press("k")
        
        # Move video forwards and backwards
            finger_tip_x = (landmarks[8].x)*width
            if(total_fingers == 1):
                print("Finger 1")
                print(finger_tip_x)
                if(finger_tip_x > width-400):
                    keyboard.press(Key.right)
                    print("Forward")      
                if(finger_tip_x < width-1500):
                    keyboard.press(Key.left)
                    print("Backward")      

        # Pinch
            finger_tip_x = int((landmarks[8].x)*width)
            finger_tip_y = int((landmarks[8].y)*height)
            thumb_tip_x = int((landmarks[4].x)*width)
            thumb_tip_y = int((landmarks[4].y)*height)
            cv2.line(img, (finger_tip_x, finger_tip_y), (thumb_tip_x, thumb_tip_y), (255,0,0), 3)                                                                                                                    

           # print(fingers. count(1))
        # print(f"Number of fingers opened: {fingers.count(1)}")
        cv2.putText(img, f"Number of Fingers Opened: {fingers.count(1)}", (100,100), cv2.FONT_HERSHEY_SCRIPT_SIMPLEX, 2, (0,0,255), 5)
        cv2.putText(img, f"Thumb Opened: {thumb}", (100,180), cv2.FONT_HERSHEY_SCRIPT_SIMPLEX, 2, (255,0,0), 5)
        cv2.putText(img, f"State: {state}", (100,260), cv2.FONT_HERSHEY_SCRIPT_SIMPLEX, 2, (0,255,0), 5)

print(width)
            
while True:
    ret,img = vid.read()
    img = cv2.flip(img, 1)
    # Detect hand landmarks
    results = hands.process(img)

    # Get landmark position from the results
    hand_landmarks = results.multi_hand_landmarks
    draw_hand_landmarks(img, hand_landmarks)
    # time.sleep(1)
    count_fingers(img, hand_landmarks)
    cv2.imshow("Count Fingers", img)
    if(cv2.waitKey(25) == 9):
        break
    


# vid.release() 
# cv2.destroyAllWindows() 