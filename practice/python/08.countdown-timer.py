import time

def timer(sec):
    print(f"\na {sec}s timer has started!\n")
    time.sleep(0.5)
    for x in range(sec, 0, -1):
        seconds = x % 60
        minutes = int(x / 60) % 60
        hours = int(x / 3600)
        print(f"{hours:02}:{minutes:02}:{seconds:02}")
        time.sleep(1)
    print("\nTimes up kid!")

while True:
    try:
        sec = int(input("Enter a time (in secs): "))
    except ValueError:
        print("Enter a correct digit!")
        continue
    timer(sec)
    break

