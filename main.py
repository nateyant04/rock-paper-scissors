import camera
import gesture_recognizer as gr
import cv2
import random


def get_computer_choice():
    return random.choice(["Closed_Fist", "Open_Palm", "Victory"])


def main():
    state = 0
    while True:
        frame = camera.read_frame()
        if frame is None:
            print("Failed to read camera")
            break

        marked_frame = gr.draw_landmarks(frame, gr.recognize_gesture(frame))
        cv2.imshow("Rock Paper Scissors", marked_frame)


        if state == 0:
            if gr.is_three_fingers_up(gr.recognize_gesture(camera.read_frame())):
                state = 1
                print("Three fingers up")

        if state == 1:
            if gr.is_two_fingers_up(gr.recognize_gesture(camera.read_frame())):
                state = 2
                print("Two fingers up")

        if state == 2:
            if gr.is_one_finger_up(gr.recognize_gesture(camera.read_frame())):
                state = 3
                print("One finger up")

        if state == 3:
            if gr.get_gesture_label(camera.read_frame()) == "Closed_Fist":
                state = 0
                comp_choice = get_computer_choice()
                print(comp_choice)
                if comp_choice == "Victory":
                    print("You Win!")
                elif comp_choice == "Open_Palm":
                    print("You lose")
                else:
                    print("Tie")
            elif gr.get_gesture_label(camera.read_frame()) == "Open_Palm":
                state = 0
                comp_choice = get_computer_choice()
                print(comp_choice)
                if comp_choice == "Closed_Fist":
                    print("You Win!")
                elif comp_choice == "Victory":
                    print("You lose")
                else:
                    print("Tie")
            elif gr.get_gesture_label(camera.read_frame()) == "Victory":
                state = 0
                comp_choice = get_computer_choice()
                print(comp_choice)
                if comp_choice == "Open_Palm":
                    print("You Win!")
                elif comp_choice == "Closed_Fist":
                    print("You lose")
                else:
                    print("Tie")

        key = cv2.waitKey(1) & 0xFF
        if key == ord("f"):
            frame = camera.get_frame()
            gr.recognize_gesture_print(frame)
            print("Frame captured")
        if key == ord("q"):
            camera.release_camera()
            cv2.destroyAllWindows()
            break


if __name__ == "__main__":
    main()