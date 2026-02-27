def tax():
    income=float(input("Enter your family income in lacks :"))
    print(f"Your family income {income}L ")
    if income<2.5:
        print("No tax")
    elif income<5:
        print("Tax : 5%")
        print(f"Total tax amount: {income*.05}L")
    elif income<10:
        print("Tax : 10%")
        print(f"Total tax amount: {income*.10}L")
    elif income>10:
        print("Tax : 30%")
        print(f"Total tax amount: {income*.3}L")
if __name__=="__main__":
    tax()