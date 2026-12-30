# Digital Whiteboard

A gesture-controlled digital whiteboard built with Python, OpenCV and MediaPipe. It detects a hand through a webcam and lets the user draw and erase directly over the live camera feed without using a mouse.

**Status:** Working prototype

## Demo

![Animated preview of drawing and erasing with hand gestures](demo/Digital-Whiteboard-Preview.gif)

[Download the full 47-second demonstration (MP4, 2.8 MB)](https://raw.githubusercontent.com/AntonioBarragan10/Digital-Whiteboard/main/demo/Digital-Whiteboard-Demo.mp4).

## Features

- Real-time single-hand landmark detection.
- Drawing and erasing using fingertip proximity.
- Persistent drawing canvas over the camera image.
- Moving average of the last three index-finger coordinates to smooth strokes.

## Technologies

- Python
- OpenCV — camera capture, drawing and display
- MediaPipe Hand Landmarker — hand landmark detection
- NumPy — canvas management

## Project structure

```text
Digital-Whiteboard/
├── FinalOpenCV.py         # Main application
├── prototypes/
│   ├── camara.py          # Hand landmark and finger detection
│   └── main.py            # Separate camera and whiteboard windows
├── demo/
│   ├── Digital-Whiteboard-Demo.mp4
│   └── Digital-Whiteboard-Preview.gif
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

You will need Python, a webcam and a desktop environment capable of displaying OpenCV windows.

1. Clone this repository or download the source code.
2. Open a terminal in the project directory.
3. Create a virtual environment and install the dependencies.

   ```bash
   python -m venv .venv
   ```

   Activate it on Windows (PowerShell):

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   On macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

   Then install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Download the Hand Landmarker model from the [official MediaPipe model guide](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker#models) and save it as `hand_landmarker.task` in the project root, beside `FinalOpenCV.py`. The third-party model is not bundled with this repository.
5. Run the application:

   ```bash
   python FinalOpenCV.py
   ```

## How to use

| Gesture | Action |
| --- | --- |
| Bring the thumb and index fingertips together | Draw a green stroke |
| Bring the index and middle fingertips together, keeping the thumb away | Erase part of the drawing |
| Release both gestures | Move without drawing |
| Press Esc | Close the application |

## How it works

1. OpenCV captures and mirrors the webcam feed.
2. MediaPipe detects hand landmarks in each frame.
3. The application computes pixel distances between fingertips to determine the active gesture.
4. A three-point moving average smooths the index-finger movement.
5. OpenCV draws or erases on a persistent canvas, then combines it with the camera frame.

## Current limitations

- Gesture thresholds are fixed in pixels, so hand distance and camera resolution can affect detection.
- Supports one hand at a time.
- The canvas is temporary and is not currently saved to disk.
- The earlier prototypes are included for reference; their behavior is less polished than the main application.

## Author

Juan Antonio Barragán González — [GitHub](https://github.com/AntonioBarragan10)

This project was developed as a practical exploration of computer vision, hand landmark detection and gesture-based interaction.
