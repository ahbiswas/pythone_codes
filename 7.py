age=int(input("Enter age : "))
citizenship=input("Is indian : yes/no : ")
if citizenship=="yes":
    if age >= 18 and age<25:
        print("Eligible as voter.")
        print("Not eligible to stand for election.")
    elif age > 25:
        print("Eligible as a voter.")
        print("Eligible to stand for election.")
    else:
        print("Not eligible as voter.")
else:
    print("You are not a citizen.")
    print("Not Eligible to vote. ")
