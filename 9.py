import time
signal_color = input("Enter signal color (red, yellow, green, blinking yellow): ")
signal_time = int(input("Enter signal time in seconds: "))
if signal_color == "red":
    action = "Stop"
elif signal_color == "yellow":
    action = "Ready"
elif signal_color == "green":
    action = "Go"
elif signal_color == "blinking yellow":
    action = "Caution - Malfunction! Proceed with care."
else:
    action = "Invalid signal color!"
print(f"Signal color: {signal_color.capitalize()}, Time: {signal_time} seconds")
print(f"Action: {action}")

while signal_time > 0:
    print("Time left:", signal_time, "seconds")
    time.sleep(1)
    signal_time -= 1
if signal_color == "red" or signal_color == "yellow":
    action = "Go"
elif signal_color == "green":
    action = "Stop"
elif signal_color == "blinking yellow":
    action = "Caution - Malfunction! Proceed with care."
else:
    action = "Invalid signal color!"
print("Action after countdown:", action)