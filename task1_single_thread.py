import threading
import time


def display_numbers():
    for number in range(1, 6):
        print(number)
        time.sleep(1)


thread = threading.Thread(target=display_numbers)
thread.start()
thread.join()

print("Program completed.")
