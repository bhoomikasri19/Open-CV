import cv2

# Load Haar Cascades
face_cascade = cv2.CascadeClassifier(
    "/Users/bhoomikasrivastava19/Documents/open cv/haarcascade_frontalface_default.xml"
)
eye_cascade = cv2.CascadeClassifier(
    "/Users/bhoomikasrivastava19/Documents/open cv/haarcascade_eye.xml"
)
smile_cascade = cv2.CascadeClassifier(
    "/Users/bhoomikasrivastava19/Documents/open cv/haarcascade_smile.xml"
)

# Open camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Camera not opened")
    exit()

while True:
    ret, frame = cap.read()

    # VERY IMPORTANT check
    if not ret or frame is None:
        print("❌ Frame not received")
        continue

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.1, 5)

    for (x, y, w, h) in faces:
        # Face rectangle
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        roi_gray = gray[y:y + h, x:x + w]

        # Eye detection
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 10)
        if len(eyes) > 0:
            cv2.putText(
                frame,
                "Eyes Detected",
                (x, y - 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,          # fontScale MUST be float
                (0, 255, 0),
                2
            )

        # Smile detection
        smiles = smile_cascade.detectMultiScale(roi_gray, 1.7, 20)
        if len(smiles) > 0:
            cv2.putText(
                frame,
                "Smile Detected",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

    cv2.imshow("Smart Face Detector", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()