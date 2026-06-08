import pyttsx3
from save_workout import save_workout
import cv2
import mediapipe as mp
import numpy as np

engine = pyttsx3.init()

# MediaPipe setup
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
mp_draw = mp.solutions.drawing_utils

# Video capture
cap = cv2.VideoCapture(0)

# Variables
counter = 0
stage = None
accuracy = 0

# Function to calculate angle
def calculate_angle(a, b, c):

    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - \
              np.arctan2(a[1]-b[1], a[0]-b[0])

    angle = np.abs(radians * 180.0 / np.pi)

    if angle > 180:
        angle = 360 - angle

    return angle


while cap.isOpened():

    ret, frame = cap.read()
    if not ret:
        break

    # Convert BGR to RGB
    image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process image
    results = pose.process(image)

    # Convert back to BGR
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    feedback = ""

    try:
        landmarks = results.pose_landmarks.landmark

        hip = [
            landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].x,
            landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].y
        ]

        knee = [
            landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].x,
            landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].y
        ]

        ankle = [
            landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].x,
            landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].y
        ]

        angle = calculate_angle(hip, knee, ankle)

        cv2.putText(
            image,
            str(int(angle)),
            tuple(np.multiply(knee, [640, 480]).astype(int)),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 255),
            2,
            cv2.LINE_AA
        )

        if angle > 160:
            stage = "UP"
            feedback = "Stand Straight"
            accuracy = 60

        elif angle < 90 and stage == "UP":
            stage = "DOWN"
            counter += 1
            feedback = "Good Squat"
            accuracy = 95
            engine.say("Good Squat")
            engine.runAndWait()

        else:
            feedback = "Lower More"
            accuracy = 80

    except:
        pass

    # UI box
    cv2.rectangle(image, (0, 0), (250, 80), (245, 117, 16), -1)

    cv2.putText(image, 'REPS', (15, 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)

    cv2.putText(image, str(counter), (20, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2)

    cv2.putText(image, 'STAGE', (120, 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)

    cv2.putText(image, stage if stage else "", (120, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2)

    cv2.putText(image, feedback, (50, 150),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.putText(image, f'Accuracy: {accuracy}%', (50, 200),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

    # Draw pose landmarks
    if results.pose_landmarks:
        mp_draw.draw_landmarks(
            image,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

    # SHOW WINDOW (must be inside loop)
    cv2.imshow('AI Gym Trainer', image)

    # Quit on Q (must be inside loop)
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break


print("Workout Saved")
save_workout("Squat", counter)

cap.release()
cv2.destroyAllWindows()