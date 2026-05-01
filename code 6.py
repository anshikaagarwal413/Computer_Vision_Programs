import cv2

cap = cv2.VideoCapture(0)  # 0 = default camera

if not cap.isOpened():
    print("Camera is not working!")
else:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Camera", frame)

        if cv2.waitKey(30) & 0xFF == ord('q'):
            break