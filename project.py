"""
Driver Drowsiness Detection using OpenCV Haar Cascade
ESP32 LED Control:
'1' → LED ON (Drowsy)
'0' → LED OFF (Normal)
"""

import cv2
import serial
import time

# 🔌 Connect to ESP32 (CHANGE COM PORT)
try:
    ser = serial.Serial('COM9', 115200, timeout=1)
    time.sleep(2)
    print("ESP32 Connected ✅")
except:
    ser = None
    print("ESP32 NOT connected ❌")

# Load Haar Cascades (auto path)
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_eye.xml'
)

# Camera
cap = cv2.VideoCapture(0)

eye_closed_frames = 0
THRESHOLD = 15  # sensitivity

while True:
    ret, frame = cap.read()
    if not ret:
        print("Camera error ❌")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        # Draw face
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        eyes = eye_cascade.detectMultiScale(roi_gray)

        # ❌ No eyes detected → possible drowsiness
        if len(eyes) == 0:
            eye_closed_frames += 1

            if eye_closed_frames >= THRESHOLD:
                cv2.putText(frame, "DROWSY!", (10, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

                if ser:
                    ser.write(b'1')  # LED ON

        else:
            eye_closed_frames = 0

            if ser:
                ser.write(b'0')  # LED OFF

        # Draw eye boxes
        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_color, (ex, ey),
                          (ex+ew, ey+eh), (0, 255, 0), 2)

    # Show output
    cv2.imshow("Drowsiness Detection", frame)

    # Exit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()

if ser:
    ser.close()