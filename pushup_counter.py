import cv2
import mediapipe as mp
import numpy as np
import pygame
pygame.mixer.init()
import os

import time
last_warning_time = 0  # before the loop



mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

def calculate_angle(a, b, c):
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
    angle = np.abs(radians*180.0/np.pi)

    if angle > 180.0:
        angle = 360 - angle

    return angle

# Initialize webcam
cap = cv2.VideoCapture(0)

# Setup video recording
frame_width = int(cap.get(3))
frame_height = int(cap.get(4))
output_path = 'pushup_counter_output.mp4'
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(output_path, fourcc, 12.0, (frame_width, frame_height))

counter = 0
stage = None
started = False

with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Process image
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image.flags.writeable = False
        results = pose.process(image)

        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        try:
            landmarks = results.pose_landmarks.landmark

            # Right arm coordinates
            shoulder = [landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].x,
                        landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y]
            elbow = [landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW.value].x,
                     landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW.value].y]
            wrist = [landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value].x,
                     landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value].y]

            # Calculate angle
            angle = calculate_angle(shoulder, elbow, wrist)

            # Show angle on screen
            cv2.putText(image, f'Angle: {int(angle)}',
                        (50, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

           # Check if push-up started
            if angle < 90:
                started = True

            if started:
                if angle > 160:
                    stage = "up"
                if angle < 90 and stage == 'up':
                    stage = "down"
                    counter += 1
                    print("Count:", counter)  # Debug in terminal
                    sound_path = os.path.join("sounds", f"{counter}.wav").replace("\\", "/")
                    if os.path.exists(sound_path):
                        pygame.mixer.Sound(sound_path).play()



        

            # Show counter
            cv2.putText(image, f'Push-Ups: {counter}',
                        (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

        except:
            cv2.putText(image, "Make sure your body is visible!",
                        (30, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            # sound_path = os.path.join("sounds", "body_not_visible.wav").replace("\\", "/")
            # if os.path.exists(sound_path):
            #     pygame.mixer.Sound(sound_path).play()
            #global last_warning_time
            if time.time() - last_warning_time > 2:  # wait 3 seconds between warnings
                sound_path = os.path.join("sounds", "body_not_visible.mp3").replace("\\", "/")
                if os.path.exists(sound_path):
                    pygame.mixer.Sound(sound_path).play()
                    last_warning_time = time.time()

        # Draw pose landmarks
        mp_drawing.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        # Write to video
        out.write(image)

        # Show output
        cv2.imshow('Push-Up Counter + Recorder', image)

        # Exit on ESC or q
        key = cv2.waitKey(10) & 0xFF
        if key == 27 or key == ord('q'):
            break

# Cleanup
cap.release()
out.release()
cv2.destroyAllWindows()
