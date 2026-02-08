## Push-Up Counter with Pose Detection and Voice Instructions
This project uses OpenCV and MediaPipe to detect push-ups in real-time via your webcam.
It also plays audio feedback for each completed push-up and warns you if your body is not visible.

## Features
* Real-time pose detection using MediaPipe
* Push-up counting based on elbow angle
* Audio feedback using Pygame (1.wav, 2.wav, etc.)
* Warning sound if body is not visible
* Automatic recording of the workout to an MP4 file

## Folder Structure
push-up-counter/
│
├── pushup_counter.py        # Main script
├── requirements.txt         # Dependencies
├── README.md                # Project description
├── sounds/                  # Audio feedback files
│   ├── 1.wav
│   ├── 2.wav ...........to x.wav
│   ├── body_not_visible.mp3
└── pushup_counter_output.mp4 # Recorded workout video

## Requirements
```bash
Python 3.10+ 
Webcam
Sound files in WAV format

# Install the required libraries using pip:
pip install -r requirements.txt

# How to Run
#Clone the repository or download the .py file:
#Open terminal and run:
python pushup_counter.py

# How to Stop/Exit
Press q

#Note
=>Make sure your full body (especially arms) is visible to the webcam.

##  Output
Repetitions are displayed on the screen live
Angle of the elbow is shown for feedback
A video named pushup_counter_output.mp4 is saved in the current folder

#Feedback or Any queries?
Feel free to reach out via LinkedIn
or email: suwethas71@gmail.com

#Author
Suwethas71
* Suwetha E *

