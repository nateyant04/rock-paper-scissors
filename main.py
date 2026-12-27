import camera
import gesture_recognizer as gr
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
        result = gr.recognize_gesture(frame)

        if state == 0:
            if gr.is_three_fingers_up(result):
                state = 1
                print("Three fingers up")
        elif state == 1:
            if gr.is_two_fingers_up(result):
                state = 2
                print("Two fingers up")
        elif state == 2:
            if gr.is_one_finger_up(result):
                state = 3
                print("One finger up")

        elif state == 3:
            label = gr.get_gesture_label(result)
            if label == "Closed_Fist":
                state = 0
                comp_choice = get_computer_choice()
                print(comp_choice)
                if comp_choice == "Victory":
                    print("You Win!")
                elif comp_choice == "Open_Palm":
                    print("You lose")
                else:
                    print("Tie")
            elif label == "Open_Palm":
                state = 0
                comp_choice = get_computer_choice()
                print(comp_choice)
                if comp_choice == "Closed_Fist":
                    print("You Win!")
                elif comp_choice == "Victory":
                    print("You lose")
                else:
                    print("Tie")
            elif label == "Victory":
                state = 0
                comp_choice = get_computer_choice()
                print(comp_choice)
                if comp_choice == "Open_Palm":
                    print("You Win!")
                elif comp_choice == "Closed_Fist":
                    print("You lose")
                else:
                    print("Tie")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Game Stopped")
    finally:
        camera.release_camera()