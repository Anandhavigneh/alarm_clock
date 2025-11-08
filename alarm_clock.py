from playsound import playsound
import time
from pathlib import Path
import winsound

clear = "\033[2J"
clear_and_return = "\033[H"


def alarm(seconds):
    time_elapsed = 0
    print(clear)

    # locate alarm.mp3 next to this script
    alarm_file = Path(__file__).parent / "alarm.mp3"

    while time_elapsed < seconds:
        time.sleep(1)
        time_elapsed += 1

        time_left = seconds - time_elapsed
        minutes_left = time_left // 60
        seconds_left = time_left % 60

        print(f"{clear_and_return}{minutes_left:02d}:{seconds_left:02d}")

    # try to play the MP3 if it exists, otherwise use a fallback beep
    if alarm_file.exists():
        try:
            playsound(str(alarm_file))
        except Exception as e:
            print(f"Failed to play {alarm_file}: {e}")
            for _ in range(5):
                winsound.Beep(1000, 500)
    else:
        print(f"Alarm file not found at {alarm_file}; using system beep as fallback.")
        for _ in range(5):
            winsound.Beep(1000, 500)


minutes = int(input("How many min to wait:"))
seconds = int(input("How many sec to wait: "))
total = minutes * 60 + seconds
alarm(total)