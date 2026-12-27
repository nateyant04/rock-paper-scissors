import cv2

camera = cv2.videoCapture(0)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not camera.isOpened():
    raise RuntimeError("Cannot open camera")

while True:
    success, frame = camere.read()

    if not success:
        print("Failed to read camera")
        break

    frame = cv2.flip(frame, 1)#so the camera

    cv2.imshow("Rock Paper Scissors", frame)#displays a live feed

    if cv2.waitKey(1) & 0xFF == ord("q"):#if the user presses q, the program will exit the loop
        break

camera.release()
cv2.destroyAllWindows()