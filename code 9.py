import cv2

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

print('done')
git config --global user.name "Anshika Agarwal"
git config --global user.email "tumhara_email@gmail.com"
cap = cv2.VideoCapture(0)

while True:
    status, img = cap.read()
    if not status:
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    if len(faces) > 0:
        (x, y, w, h) = faces[0]
        cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
    else:
        print("No face detected")

    cv2.imshow('Detected Face', img)

    # PRESS 'q' TO EXIT
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Properly close camera
cap.release()
cv2.destroyAllWindows()