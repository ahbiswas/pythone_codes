date, month, year = map(int, input("Enyer date-month-year ").split('-'))
if month in (1,3,5,7,8,10,12):
    if (date>1 and date<32):
        print("Valid")
    else:
        print("Invalid")
elif month in (4,6,9,11):
    if (date>1 and date<31):
        print("Valid")
    else:
        print("Invalid")
elif month == 2:
    if (year%100==0 and year%4 != 0) :
        if (date>0 and date<29):
            print("Valid")
        else:
            print("Invalid")
    elif (year%400==0 or year%4==0):
        if (date>0 and date<30):
            print("Valid")
        else:
            print("Invalid")
    else:
        print("Invalid")
