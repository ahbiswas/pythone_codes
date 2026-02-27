def day_type():
    week_days=["monday","tuesday","wednesday","thruday","friday"]
    weekend_days=["saturday","sunday"]
    tasks={
        "monday" : "Solve python asssignments.",
        "tuesday":"Solve ML assignments.",
        "wednesday":"Solve statistics problems.",
        "thrusday" : "Solve mathematics problem.",
        "friday" : "Solve economics problems",
        "saturday" : "Play Football",
        "sunday" : "Play Cricket"
    }
    a=input("Enter the name of the day: ")
    if a in week_days:
        print("Week day")
        print(f"Task is :{tasks[a]}")
    elif a in week_days:
        print("Weekend day")
        print(f"Task is :{tasks[a]}")
    else:
        print("Enter valid inputs.")
if __name__=="__main__":
    day_type()

