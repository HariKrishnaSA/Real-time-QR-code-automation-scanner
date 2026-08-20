Master QR Scanner:

 A real-time, computer vision-based QR code detection and browser automation application built with Python, OpenCV, and Pyzbar. The script streams live webcam video at 720p, tracks QR code boundaries with a dynamic visual HUD, and automatically opens decoded URLs in the default browser with built-in cooldown protection against spam. 

Key Highlights: 

 Real-Time Live Feed: Captures 720p (1280x720) video with horizontal mirror flipping for natural interactions. 
 
Instant Decoding: Decodes standard QR codes in real time using pyzbar. 

Visual HUD Overlays: Renders dynamic green bounding polygons around detected QR codes alongside live status indicators. 

Automated Web Launch: Opens detected links in a new browser tab instantly via Python's standard webbrowser module.  

Spam Prevention: Implements a configurable 3-second cooldown logic to prevent continuous tab opening on static frames.  

Quick Exit: Press Q at any time to safely terminate the video capture and close active windows.  

Tech Stack & DependenciesLanguage: 

Python  Computer Vision: opencv-python (cv2)  

QR Decoding: pyzbar  Array Computation: numpy  

Standard Libraries: webbrowser, time 
