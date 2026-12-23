"""
============================================================
  ADVANCED DROWSINESS DETECTION — OpenCV Only  (OPTIMIZED)
  Works on Python 3.13 | No MediaPipe | No Dlib
  Uses: Haar Cascade (alt2) + CLAHE + EAR estimation
  Fixes:
    ✔ Non-blocking ESP32 HTTP calls (background thread)
    ✔ Better cascade (frontalface_alt2 + frontalface_alt)
    ✔ CLAHE preprocessing (handles dim / mixed lighting)
    ✔ Face ROI tracking across frames (handles missed frames)
    ✔ Tighter eye ROI + improved EAR scoring
    ✔ Tuned detection parameters
============================================================
  pip install opencv-python numpy requests
============================================================
"""

import cv2
import numpy as np
import time
import threading
import requests
from collections import deque

# ─────────────────────────────────────────────
#  ESP32 Config
# ─────────────────────────────────────────────
ESP32_IP     = "10.37.217.202"
MOTOR_ON_URL = f"http://{ESP32_IP}/ON"   # drowsy  → stop motor  
MOTOR_OFF_URL= f"http://{ESP32_IP}/OFF"  # awake   → run motor   

_esp32_lock       = threading.Lock()
_last_esp32_cmd   = None   # "ON" | "OFF"
_esp32_busy       = False

def _send_esp32(cmd: str):
    """Send ESP32 command in background thread — never blocks main loop."""
    global _esp32_busy, _last_esp32_cmd
    url = MOTOR_ON_URL if cmd == "ON" else MOTOR_OFF_URL
    try:
        requests.get(url, timeout=1.5)
        print(f"[ESP32] Motor {'STOPPED' if cmd=='ON' else 'RUNNING'}")
    except Exception as e:
        print(f"[ESP32] Failed: {e}")
    finally:
        with _esp32_lock:
            _esp32_busy = False

def send_esp32(cmd: str):
    """Non-blocking wrapper — skips if same command or still busy."""
    global _esp32_busy, _last_esp32_cmd
    with _esp32_lock:
        if _last_esp32_cmd == cmd or _esp32_busy:
            return
        _last_esp32_cmd = cmd
        _esp32_busy     = True
    t = threading.Thread(target=_send_esp32, args=(cmd,), daemon=True)
    t.start()


# ─────────────────────────────────────────────
#  Load Cascades  (three face cascades for redundancy)
# ─────────────────────────────────────────────
def _load_cascade(name):
    path = cv2.data.haarcascades + name
    cc   = cv2.CascadeClassifier(path)
    if cc.empty():
        print(f"[WARN] Could not load {name}")
    return cc

face_cascade_alt2    = _load_cascade('haarcascade_frontalface_alt2.xml')
face_cascade_alt     = _load_cascade('haarcascade_frontalface_alt.xml')
face_cascade_default = _load_cascade('haarcascade_frontalface_default.xml')
eye_cascade          = _load_cascade('haarcascade_eye_tree_eyeglasses.xml')
mouth_cascade        = _load_cascade('haarcascade_smile.xml')

# ─────────────────────────────────────────────
#  CLAHE preprocessor (much better than equalizeHist)
# ─────────────────────────────────────────────
clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))


# ─────────────────────────────────────────────
#  Tunable Parameters
# ─────────────────────────────────────────────
CALIBRATION_FRAMES  = 50    # frames to learn open-eye baseline
EAR_CLOSED_RATIO    = 0.68  # eye considered closed below this % of baseline
WARNING_SECONDS     = 1.0   # seconds closed → WARNING
ALERT_SECONDS       = 1  # seconds closed → DROWSY ALERT
SMOOTH_WINDOW       = 8     # EAR smoothing buffer
PERCLOS_WINDOW      = 300   # frames for PERCLOS metric
FACE_TRACK_FRAMES   = 8     # frames to keep last known face before "NO FACE"


# ─────────────────────────────────────────────
#  Session State
# ─────────────────────────────────────────────
calibration_scores = []
calibrated         = False
open_eye_score     = None

score_buffer       = deque(maxlen=SMOOTH_WINDOW)
perclos_buffer     = deque(maxlen=PERCLOS_WINDOW)

closed_start       = None
total_blinks       = 0
drowsy_events      = 0
session_start      = time.time()

# Face tracking — keeps last known position to survive missed frames
last_face_rect     = None
face_miss_count    = 0


# ─────────────────────────────────────────────
#  Face Detection  (tries alt2 → alt → default)
# ─────────────────────────────────────────────
def detect_faces(gray_clahe):
    """
    Try three cascades with progressively relaxed parameters.
    Returns list of (x,y,w,h) rects, largest face first.
    """
    for cascade, minn, scale in [
        (face_cascade_alt2,    4, 1.08),
        (face_cascade_alt,     4, 1.08),
        (face_cascade_default, 3, 1.10),
    ]:
        if cascade.empty():
            continue
        faces = cascade.detectMultiScale(
            gray_clahe,
            scaleFactor=scale,
            minNeighbors=minn,
            minSize=(60, 60),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        if len(faces) > 0:
            # Return largest face first
            faces = sorted(faces, key=lambda r: r[2]*r[3], reverse=True)
            return faces
    return []


# ─────────────────────────────────────────────
#  Eye Openness Score
# ─────────────────────────────────────────────
def eye_openness_score(gray_roi):
    """
    Vertical Sobel gradient strength = proxy for eyelid opening.
    Larger = more open.  Normalized by ROI area for scale invariance.
    """
    if gray_roi.size == 0:
        return 0.0
    roi = cv2.resize(gray_roi, (30, 15))
    roi = cv2.GaussianBlur(roi, (3, 3), 0)
    sobelY = cv2.Sobel(roi, cv2.CV_64F, 0, 1, ksize=3)
    return float(np.mean(np.abs(sobelY)))


def get_eye_score(gray_clahe, faces):
    """
    For the primary (largest) face, find up to 2 eyes
    and return combined openness score + eye rectangles.
    """
    if len(faces) == 0:
        return 0.0, []

    fx, fy, fw, fh = faces[0]

    # ── Tight ROI: upper 55% of face, skip top 8% (forehead) ──
    roi_y1 = fy + int(fh * 0.08)
    roi_y2 = fy + int(fh * 0.55)
    roi_x1, roi_x2 = fx, fx + fw
    eye_gray = gray_clahe[roi_y1:roi_y2, roi_x1:roi_x2]

    eyes = eye_cascade.detectMultiScale(
        eye_gray,
        scaleFactor=1.08,
        minNeighbors=4,
        minSize=(int(fw * 0.12), int(fw * 0.08)),
        maxSize=(int(fw * 0.40), int(fw * 0.35)),
    )

    # Fallback to basic eye cascade if tree_eyeglasses found nothing
    if len(eyes) == 0:
        eyes = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_eye.xml'
        ).detectMultiScale(
            eye_gray,
            scaleFactor=1.08,
            minNeighbors=3,
            minSize=(int(fw * 0.10), int(fw * 0.07)),
        )

    scores     = []
    eye_rects  = []

    # Filter: keep only top-half eyes (discard mouth/nose false positives)
    roi_h = roi_y2 - roi_y1
    valid_eyes = [e for e in eyes if e[1] < roi_h * 0.65]
    valid_eyes = sorted(valid_eyes, key=lambda e: e[2]*e[3], reverse=True)[:2]

    for (ex, ey, ew, eh) in valid_eyes:
        eye_roi = eye_gray[ey:ey+eh, ex:ex+ew]
        s = eye_openness_score(eye_roi)
        scores.append(s)
        eye_rects.append((roi_x1 + ex, roi_y1 + ey, ew, eh))

    combined = float(np.mean(scores)) if scores else 0.0
    return combined, eye_rects


# ─────────────────────────────────────────────
#  Yawn Detection
# ─────────────────────────────────────────────
def detect_yawn(gray_clahe, faces):
    if len(faces) == 0:
        return False
    fx, fy, fw, fh = faces[0]
    y1 = fy + int(fh * 0.58)
    y2 = fy + fh
    mouth_gray = gray_clahe[y1:y2, fx:fx+fw]
    mouths = mouth_cascade.detectMultiScale(
        mouth_gray,
        scaleFactor=1.5,
        minNeighbors=18,
        minSize=(int(fw*0.25), int(fh*0.08)),
    )
    for (mx, my, mw, mh) in mouths:
        if 0.8 < (mw / (mh + 1e-6)) < 3.2:
            return True
    return False


# ─────────────────────────────────────────────
#  HUD Drawing
# ─────────────────────────────────────────────
BADGE = {
    "AWAKE":   ((0, 110, 40),  (0, 255, 100), "AWAKE"),
    "WARNING": ((0, 110, 140), (0, 220, 255), "WARNING"),
    "DROWSY":  ((0, 0, 150),   (0, 60, 255),  "!! DROWSY ALERT !!"),
    "YAWN":    ((90, 60, 0),   (200, 160, 0), "YAWN DETECTED"),
    "NO FACE": ((55, 55, 55),  (160, 160, 160), "NO FACE"),
}

def draw_hud(frame, norm_score, state, elapsed, calib_pct, perclos):
    h, w = frame.shape[:2]

    # Top bar
    ov = frame.copy()
    cv2.rectangle(ov, (0, 0), (w, 95), (10, 10, 10), -1)
    cv2.addWeighted(ov, 0.72, frame, 0.28, 0, frame)

    cv2.putText(frame, "DROWSINESS DETECTION SYSTEM",
                (10, 22), cv2.FONT_HERSHEY_DUPLEX, 0.60, (200, 200, 200), 1)

    sc = (0, 255, 100) if norm_score > 0.65 else \
         (0, 220, 255) if norm_score > 0.35 else (0, 60, 255)
    cv2.putText(frame, f"Eye Score : {norm_score:.2f}",
                (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.55, sc, 1)

    pc = (0, 60, 255) if perclos > 30 else \
         (0, 220, 255) if perclos > 15 else (160, 160, 160)
    cv2.putText(frame, f"PERCLOS   : {perclos:.1f}%",
                (10, 72), cv2.FONT_HERSHEY_SIMPLEX, 0.50, pc, 1)

    cv2.putText(frame, f"Blinks : {total_blinks}",
                (w-145, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.50, (180,180,180), 1)
    cv2.putText(frame, f"Drowsy : {drowsy_events}",
                (w-145, 52), cv2.FONT_HERSHEY_SIMPLEX, 0.50, (100,160,255), 1)
    mm, ss = int(elapsed//60), int(elapsed%60)
    cv2.putText(frame, f"Time   : {mm:02d}:{ss:02d}",
                (w-145, 74), cv2.FONT_HERSHEY_SIMPLEX, 0.50, (140,140,140), 1)

    # State badge
    bg, fg, label = BADGE.get(state, ((55,55,55),(200,200,200), state))
    (tw, th), _   = cv2.getTextSize(label, cv2.FONT_HERSHEY_DUPLEX, 0.75, 2)
    bx = w//2 - tw//2 - 10
    cv2.rectangle(frame, (bx, 106), (bx+tw+20, 106+th+16), bg, -1)
    cv2.putText(frame, label, (bx+10, 106+th+6),
                cv2.FONT_HERSHEY_DUPLEX, 0.75, fg, 2)

    # Calibration progress bar
    if not calibrated:
        bw = int((w - 20) * calib_pct)
        cv2.rectangle(frame, (10, h-32), (w-10, h-12), (40,40,40), -1)
        cv2.rectangle(frame, (10, h-32), (10+bw, h-12), (0,200,100), -1)
        cv2.putText(frame,
                    f"Calibrating — keep eyes OPEN  {int(calib_pct*100)}%",
                    (14, h-16), cv2.FONT_HERSHEY_SIMPLEX, 0.43, (200,255,200), 1)

    # Closed-duration bar
    if closed_start is not None:
        dur  = min(time.time() - closed_start, ALERT_SECONDS + 0.5)
        pct  = dur / (ALERT_SECONDS + 0.5)
        blen = int(pct * (w - 20))
        bc   = (0, 60, 255) if dur > ALERT_SECONDS else \
               (0, 220, 255) if dur > WARNING_SECONDS else (0, 200, 80)
        cv2.rectangle(frame, (10, h-55), (10+blen, h-42), bc, -1)
        cv2.rectangle(frame, (10, h-55), (w-10, h-42), (80,80,80), 1)
        cv2.putText(frame, f"Eyes closed: {dur:.1f}s",
                    (14, h-45), cv2.FONT_HERSHEY_SIMPLEX, 0.37, (255,255,255), 1)

    # Footer hint
    cv2.putText(frame, "Q = quit    R = recalibrate",
                (10, h-8), cv2.FONT_HERSHEY_SIMPLEX, 0.37, (80,80,80), 1)

    # Vertical eye score bar (right edge)
    bx2, bt, bb = w-18, 100, h-60
    bh2 = bb - bt
    cv2.rectangle(frame, (bx2, bt), (bx2+10, bb), (40,40,40), -1)
    fh2  = int(min(norm_score, 1.0) * bh2)
    fc   = (0,200,80) if norm_score > 0.65 else \
           (0,220,255) if norm_score > 0.35 else (0,60,255)
    cv2.rectangle(frame, (bx2, bb-fh2), (bx2+10, bb), fc, -1)
    ty = int(bb - EAR_CLOSED_RATIO * bh2)
    cv2.line(frame, (bx2-4, ty), (bx2+14, ty), (0,220,255), 1)
    cv2.putText(frame, "EYE", (bx2-6, bb+12),
                cv2.FONT_HERSHEY_SIMPLEX, 0.32, (140,140,140), 1)


def draw_eye_boxes(frame, eye_rects, color):
    for (ex, ey, ew, eh) in eye_rects:
        cv2.rectangle(frame, (ex, ey), (ex+ew, ey+eh), color, 2)
        cx, cy = ex + ew//2, ey + eh//2
        cv2.drawMarker(frame, (cx, cy), color,
                       cv2.MARKER_CROSS, 12, 1, cv2.LINE_AA)


def perclos_value():
    if len(perclos_buffer) < 10:
        return 0.0
    return sum(perclos_buffer) / len(perclos_buffer) * 100


# ─────────────────────────────────────────────
#  Camera Setup
# ─────────────────────────────────────────────
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH,  800)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 600)
cap.set(cv2.CAP_PROP_FPS,          30)
cap.set(cv2.CAP_PROP_BUFFERSIZE,   1)   # reduce lag

print("\n[INFO] Keep eyes OPEN for calibration…")
print("[INFO] Q = quit  |  R = recalibrate\n")


# ─────────────────────────────────────────────
#  Main Loop
# ─────────────────────────────────────────────
while True:
    ret, frame = cap.read()
    if not ret:
        print("[ERR] Camera read failed")
        break

    frame   = cv2.flip(frame, 1)
    now     = time.time()
    elapsed = now - session_start

    # ── Preprocessing ──
    gray  = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray_clahe = clahe.apply(gray)   # adaptive contrast — handles dim light

    # ── Face Detection with tracking fallback ──
    faces = detect_faces(gray_clahe)

    if len(faces) > 0:
        last_face_rect = faces[0]
        face_miss_count = 0
    else:
        face_miss_count += 1
        if face_miss_count <= FACE_TRACK_FRAMES and last_face_rect is not None:
            # Use last known face position for a few frames
            faces = [last_face_rect]
        else:
            last_face_rect = None

    state      = "NO FACE"
    norm_score = 0.0

    if len(faces) > 0:
        # Draw face rectangle
        fx, fy, fw, fh = faces[0]
        color_face = (80, 160, 255)
        cv2.rectangle(frame, (fx, fy), (fx+fw, fy+fh), color_face, 2)
        cv2.putText(frame, "FACE", (fx, fy-6),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.45, color_face, 1)

        raw_score, eye_rects = get_eye_score(gray_clahe, faces)
        score_buffer.append(raw_score)
        smooth_score = float(np.mean(score_buffer))

        # ── Calibration ──
        if not calibrated:
            calibration_scores.append(smooth_score)
            if len(calibration_scores) >= CALIBRATION_FRAMES:
                open_eye_score = float(np.percentile(calibration_scores, 80))
                calibrated     = True
                print(f"[OK] Calibrated — open-eye score = {open_eye_score:.2f}")

        baseline   = open_eye_score if (calibrated and open_eye_score) else 12.0
        norm_score = min(smooth_score / (baseline + 1e-6), 1.0)
        threshold  = EAR_CLOSED_RATIO

        eye_color = (0, 255, 100) if norm_score > threshold else (0, 60, 255)
        draw_eye_boxes(frame, eye_rects, eye_color)

        is_yawn = detect_yawn(gray_clahe, faces)

        # ── State Machine ──
        if norm_score < threshold:
            perclos_buffer.append(1)
            if closed_start is None:
                closed_start = now
            dur = now - closed_start

            if dur > ALERT_SECONDS:
                state = "DROWSY"
                drowsy_events += 1
                send_esp32("ON")          # non-blocking
            elif dur > WARNING_SECONDS:
                state = "WARNING"
            else:
                state = "AWAKE"
        else:
            perclos_buffer.append(0)
            if closed_start is not None:
                dur = now - closed_start
                if 0.05 < dur < 0.45:
                    total_blinks += 1
                closed_start = None
            state = "AWAKE"
            send_esp32("OFF")             # non-blocking

        if is_yawn and state == "AWAKE":
            state = "YAWN"

    else:
        perclos_buffer.append(0)
        closed_start = None
        score_buffer.clear()

    calib_pct = min(len(calibration_scores) / CALIBRATION_FRAMES, 1.0)
    draw_hud(frame, norm_score, state, elapsed, calib_pct, perclos_value())

    cv2.imshow("Drowsiness Detection System", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('r'):
        calibration_scores.clear()
        calibrated      = False
        open_eye_score  = None
        score_buffer.clear()
        last_face_rect  = None
        face_miss_count = 0
        print("[INFO] Recalibrating — keep eyes open…")

# ─────────────────────────────────────────────
#  Cleanup
# ─────────────────────────────────────────────
cap.release()
cv2.destroyAllWindows()

print("\n─── Session Summary ───────────────────")
print(f"  Duration     : {int(elapsed//60):02d}:{int(elapsed%60):02d}")
print(f"  Total blinks : {total_blinks}")
print(f"  Drowsy events: {drowsy_events}")
print(f"  PERCLOS avg  : {perclos_value():.1f}%")
print("────────────────────────────────────────\n")   