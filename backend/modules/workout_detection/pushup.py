import pyttsx3
from save_workout import save_workout
import cv2
import mediapipe as mp
import numpy as np

# MediaPipe setup
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

mp_draw = mp.solutions.drawing_utils

# Video capture
cap = cv2.VideoCapture(0)

# Variables
counter = 0
stage = None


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

        # RIGHT ARM POINTS
        shoulder = [
            landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].x,
            landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y
        ]

        elbow = [
            landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW.value].x,
            landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW.value].y
        ]

        wrist = [
            landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value].x,
            landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value].y
        ]

        # Calculate angle
        angle = calculate_angle(shoulder, elbow, wrist)

        # Display angle
        cv2.putText(
            image,
            str(int(angle)),
            tuple(np.multiply(elbow, [640, 480]).astype(int)),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 255),
            2,
            cv2.LINE_AA
        )

        # Pushup counter logic
        if angle > 160:

            stage = "UP"
            feedback = "Arms Straight"

        elif angle < 70 and stage == "UP":

            stage = "DOWN"
            counter += 1
            feedback = "Good Pushup"

        else:

            feedback = "Go Lower"

    except:
        pass

    # Draw counter box
    cv2.rectangle(
        image,
        (0, 0),
        (250, 80),
        (245, 117, 16),
        -1
    )

    # REPS label
    cv2.putText(
        image,
        'REPS',
        (15, 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 0),
        2
    )

    # Counter value
    cv2.putText(
        image,
        str(counter),
        (20, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        2,
        (255, 255, 255),
        2
    )

    # STAGE label
    cv2.putText(
        image,
        'STAGE',
        (120, 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 0, 0),
        2
    )

    # Stage value
    cv2.putText(
        image,
        stage if stage else "",
        (120, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        2,
        (255, 255, 255),
        2
    )

    # Feedback text
    cv2.putText(
        image,
        feedback,
        (50, 150),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Draw pose landmarks
    if results.pose_landmarks:

        mp_draw.draw_landmarks(
            image,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

    # Show webcam
    cv2.imshow('AI Pushup Trainer', image)

    # Quit on Q
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break


print("Workout Saved")

save_workout("Pushup", counter)

cap.release()

cv2.destroyAllWindows()