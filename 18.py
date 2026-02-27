def bmi():
    h=float(input("Enter your Heigt Foot: "))
    w=float(input("Enter your weight in kg: "))
    sex=input("Enter your gender : (male/female)")
    h1=h*0.3048
    bmi_=w/h1**2
    print("Your BMI is : ",bmi_)
    print(f"Your Height is {h1} meter")
    print(f"Your weight is {w} kg")
    print(f"Your sex type is {sex}.")
    if bmi_<18.5:
        print("You are Underweight")
    elif bmi_<=24.9:
        print("You are Normal")
    elif bmi_<=29.9:
        print("You are Overweight")
    elif bmi_>29.:
        print("You are Obese")
if __name__=="__main__":
    bmi()