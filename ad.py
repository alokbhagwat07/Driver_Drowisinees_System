import cv2
import serial
import time

# Serial connection
try:
    ser = serial.Serial('COM8', 115200, timeout=1)
    time.sleep(2)
    print("ESP32 Connected ")

except:
    ser = None
    print("ESP32 NOT connected ")

# Haar cascades (OpenCV)
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)
eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_eye.xml'
)

cap = cv2.VideoCapture(0)

#  Time tracking
eyes_closed_start = None
no_eye_detect_start = None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    eyes_detected = False

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        eyes = eye_cascade.detectMultiScale(roi_gray)

        if len(eyes) > 0:
            eyes_detected = True

        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_color, (ex, ey),
                          (ex+ew, ey+eh), (0, 255, 0), 2)

    current_time = time.time()

    #  CASE 1: Eyes detected
    if eyes_detected:
        eyes_closed_start = None
        no_eye_detect_start = None

        cv2.putText(frame, "AWAKE", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        if ser:
            ser.write(b'0')  # LED OFF / Buzzer OFF

    # CASE 2: Eyes NOT detected
    else:
        # Start timers
        if eyes_closed_start is None:
            eyes_closed_start = current_time

        if no_eye_detect_start is None:
            no_eye_detect_start = current_time

        closed_duration = current_time - eyes_closed_start    

        #  Warning stage (3 sec)
        if closed_duration > 2:
            cv2.putText(frame, "WARNING!", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

        #  Critical stage (7 sec)
        if closed_duration > 5:
            cv2.putText(frame, "DROWSY ALERT!", (10, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

            if ser:
                ser.write(b'1')  # LED ON + BUZZER ON

    cv2.imshow("Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()          
cv2.destroyAllWindows()
                       
if ser:
    ser.close()