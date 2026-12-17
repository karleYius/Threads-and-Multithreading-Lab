import threading
import time


def task1():
    for number in range(1, 6):
        print("Thread 1:", number)
        time.sleep(1)


def task2():
    for number in range(1, 6):
        print("Thread 2:", number)
        time.sleep(1)


thread1 = threading.Thread(target=task1)
thread2 = threading.Thread(target=task2)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print("Both threads completed.")
