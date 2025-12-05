# Simple Alarm Clock

import time

alarm_time = input("Set alarm time (HH:MM): ")

print("Alarm set for", alarm_time)

while True:
    current_time = time.strftime("%H:%M")
    
    if current_time == alarm_time:
        print("Wake up! It's", alarm_time)
        break
    
    time.sleep(1)
