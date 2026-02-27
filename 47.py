import time
start_time = input("Enter start time (HH:MM): ")
end_time = input("Enter end time (HH:MM): ")
sh, sm = map(int, start_time.split(':'))
eh, em = map(int, end_time.split(':'))
start_minutes = sh * 60 + sm
end_minutes = eh * 60 + em
print("\nClock simulation started...\nPress Ctrl+C to stop manually.\n")
while start_minutes <= end_minutes:
    hours = start_minutes // 60
    minutes = start_minutes % 60
    print(f"{hours:02d}:{minutes:02d}")
    start_minutes += 1
    time.sleep(1)
print("\nClock simulation ended.")