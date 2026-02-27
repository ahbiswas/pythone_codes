def time_format_converter():
    hours=int(input("Enter the hour of time : "))
    minute=int(input("Enter the minute of time : "))
    am_pm=input("Enter (AM/PM)").lower()
    if am_pm=="pm":
        hours=12+hours
        print(f"Time is {hours}:{minute}")
    elif am_pm=="am"and hours==12:
        hours=0
        print(f"Time is {hours}:{minute}")
    else:
        print(f"Time is {hours}:{minute}")
if __name__=="__main__":
    time_format_converter()