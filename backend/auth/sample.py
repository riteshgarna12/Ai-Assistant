import cv2
import os

# Initialize webcam
cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cam.set(3, 640)  # Frame width
cam.set(4, 480)  # Frame height

# Load face detector
cascade_path = os.path.join("backend", "auth", "haarcascade_frontalface_default.xml")
if not os.path.exists(cascade_path):
    print("Error: Haarcascade XML file not found.")
    exit()

detector = cv2.CascadeClassifier(cascade_path)

# Get user input
try:
    face_id = int(input("Enter a numeric user ID: "))
except ValueError:
    print("Invalid ID. Must be a number.")
    cam.release()
    exit()

print("Taking samples, look at the camera...")
count = 0

while True:
    ret, img = cam.read()
    if not ret:
        print("Failed to capture image")
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = detector.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    for (x, y, w, h) in faces:
        count += 1
        face_img = gray[y:y+h, x:x+w]

        # Save face sample
        filename = f"face.{face_id}.{count}.jpg"
        path = os.path.join("backend", "auth", "samples", filename)
        cv2.imwrite(path, face_img)

        # Draw rectangle around face and display
        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cv2.imshow('Face Capture', img)

    k = cv2.waitKey(100) & 0xff
    if k == 27:  # ESC key to break
        break
    elif count >= 100:  # Stop after 100 samples
        break

print("Face samples collected successfully.")
cam.release()
cv2.destroyAllWindows()
