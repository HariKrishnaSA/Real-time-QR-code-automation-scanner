import cv2
import numpy as np
from pyzbar.pyzbar import decode
import webbrowser
import time

# --- CONFIGURATION ---
CAMERA_ID = 0          # 0 is usually the built-in webcam
COOLDOWN_SECONDS = 3   # Time to wait before opening the same link again
WINDOW_NAME = "Master QR Scanner - CSE(AIML)"

def initialize_camera():
    cap = cv2.VideoCapture(CAMERA_ID)
    if not cap.isOpened():
        print("❌ Error: Could not access the webcam.")
        return None
    # Set resolution for better clarity
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    return cap

def start_master_scanner():
    cap = initialize_camera()
    if not cap: return

    last_scanned_link = None
    last_scan_time = 0

    print("-----------------------------------------------")
    print("  🔥 MASTER QR SCANNER IS LIVE 🔥")
    print("  Action: Point camera at QR to open link.")
    print("  Exit:   Press 'Q' to stop.")
    print("-----------------------------------------------")

    while True:
        success, frame = cap.read()
        if not success:
            print("❌ Failed to grab frame from camera.")
            break

        # Flip frame horizontally for a "mirror" effect (more natural for users)
        frame = cv2.flip(frame, 1)

        # 1. SCANNING ENGINE
        for qr_code in decode(frame):
            # Decode the data
            link_data = qr_code.data.decode('utf-8')
            current_time = time.time()

            # 2. LOGIC: OPEN LINK & COOLDOWN
            # Checks if it's a new link OR if 3 seconds have passed
            if link_data != last_scanned_link or (current_time - last_scan_time) > COOLDOWN_SECONDS:
                print(f"✅ [SCANNED]: {link_data}")
                webbrowser.open(link_data, new=2)
                
                last_scanned_link = link_data
                last_scan_time = current_time

            # 3. VISUAL HUD (The Square and Text)
            # Find the corners of the QR code
            points = qr_code.polygon
            if len(points) > 0:
                pts = np.array(points, np.int32)
                pts = pts.reshape((-1, 1, 2))
                
                # Draw the bounding box (Green)
                cv2.polylines(frame, [pts], True, (0, 255, 0), 4)
                
                # Draw the URL text above the box
                cv2.putText(frame, "LINK DETECTED", (points[0].x, points[0].y - 20),
                            cv2.FONT_HERSHEY_DUPLEX, 0.8, (0, 255, 0), 2)

        # 4. ADD ON-SCREEN OVERLAY (Instructions)
        cv2.putText(frame, "Status: Scanning...", (20, 40), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, "Press 'Q' to Exit", (20, 70), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # 5. SHOW WINDOW
        cv2.imshow(WINDOW_NAME, frame)

        # Break loop on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # CLEANUP
    cap.release()
    cv2.destroyAllWindows()
    print("\n[INFO] Scanner session ended successfully.")

if __name__ == "__main__":
    try:
        start_master_scanner()
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")
        