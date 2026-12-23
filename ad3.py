import cv2
import socket
import time

# -------- WIFI CONNECTION --------
ESP_IP = '10.218.112.202'   # 🔴 Change if needed
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((ESP_IP, PORT))
print("Connected to ESP32 via WiFi")

# -------- CASCADES --------
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)
eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_eye.xml'
)

cap = cv2.VideoCapture(0)

# -------- PARAMETERS --------
eyes_closed_start = None
last_command = None
DROWSY_TIME = 5  # seconds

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

        # -------- EYE DETECTION --------
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.2, 5)

        if len(eyes) >= 2:
            eyes_detected = True

        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_color, (ex, ey),
                          (ex+ew, ey+eh), (0, 255, 0), 2)

    current_time = time.time()

    # -------- LOGIC --------
    if not eyes_detected:
        # Start timer
        if eyes_closed_start is None:
            eyes_closed_start = current_time

        closed_time = current_time - eyes_closed_start

        cv2.putText(frame, f"Closed: {closed_time:.1f}s",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                    (0, 255, 255), 2)

        # -------- DROWSY CONDITION --------
        if closed_time >= DROWSY_TIME:
            cv2.putText(frame, "DROWSY ALERT!",
                        (10, 80),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                        (0, 0, 255), 2)

            if last_command != "STOP":
                client.send(b'STOP')
                last_command = "STOP"

    else:
        # RESET EVERYTHING WHEN EYES OPEN
        eyes_closed_start = None

        cv2.putText(frame, "AWAKE",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                    (0, 255, 0), 2)

        # -------- RUN CONDITION --------
        if last_command != "RUN":
            client.send(b'RUN')
            last_command = "RUN"

    cv2.imshow("Drowsiness Detection (WiFi)", frame)

    time.sleep(0.1)  # prevent overload

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
client.close()