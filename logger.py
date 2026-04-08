import socket
import cv2
import pandas as pd
import time
import os

TCP_IP = "0.0.0.0"
TCP_PORT = 5000

OUTPUT_FOLDER = "dataset_recordings"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

def list_cameras(max_tested=5):
    available = []
    for i in range(max_tested):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            available.append(i)
            cap.release()
    return available

cams = list_cameras()

if not cams:
    print("❌ No cameras found!")
    exit()

print("Available Cameras:", cams)

cam_index = int(input("Select camera index: "))
cap = cv2.VideoCapture(cam_index)

if not cap.isOpened():
    print("❌ Failed to open camera")
    exit()

fps = 20
width = int(cap.get(3))
height = int(cap.get(4))

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((TCP_IP, TCP_PORT))
server.listen(1)

print("Waiting for ESP32 connection...")
conn, addr = server.accept()
print(f"Connected from {addr}")

recording = False
data = []
video_writer = None
start_time = None

print("\nControls:")
print("▶ Press 's' → Start Recording")
print("⏹ Press 'e' → Stop & Save")
print("❌ Press 'q' → Quit\n")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    display = frame.copy()

    if recording:
        cv2.putText(display, "RECORDING", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        video_writer.write(frame)

        try:
            raw = conn.recv(1024).decode().strip()
        except:
            raw = ""

        if raw:
            lines = raw.split("\n")

            for line in lines:
                values = line.split(",")

                if len(values) != 7:
                    continue

                try:
                    parsed_values = list(map(int, values))
                except ValueError:
                    continue

                timestamp = time.time() - start_time
                row = [timestamp] + parsed_values
                data.append(row)

    cv2.imshow("Camera", display)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s') and not recording:
        SESSION_NAME = f"session_{int(time.time())}"

        CSV_FILE = os.path.join(OUTPUT_FOLDER, SESSION_NAME + "_sensor.csv")
        VIDEO_FILE = os.path.join(OUTPUT_FOLDER, SESSION_NAME + "_video.mp4")

        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        video_writer = cv2.VideoWriter(VIDEO_FILE, fourcc, fps, (width, height))

        data = []
        start_time = time.time()
        recording = True

        print("▶ Recording started...")

    elif key == ord('e') and recording:
        recording = False

        columns = [
            "timestamp",
            "ax_raw", "ay_raw", "az_raw",
            "gx_raw", "gy_raw", "gz_raw",
            "state"
        ]

        df = pd.DataFrame(data, columns=columns)
        df.to_csv(CSV_FILE, index=False)

        video_writer.release()

        print("⏹ Recording stopped & saved")
        print(f"📄 {CSV_FILE}")
        print(f"🎥 {VIDEO_FILE}")

    elif key == ord('q'):
        break

cap.release()
conn.close()
server.close()
cv2.destroyAllWindows()