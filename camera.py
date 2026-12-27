import cv2

camera = cv2.VideoCapture(0)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not camera.isOpened():
    raise RuntimeError("Cannot open camera")

def read_frame():
    success, frame = camera.read()
    if not success:
        return None
    frame = cv2.flip(frame, 1)  # Mirror the frame
    return frame


def get_frame():
    frame = read_frame()
    if frame is not None:
        cv2.imwrite("Image captures/frame.png", frame)
    return frame


def release_camera():
    camera.release()






