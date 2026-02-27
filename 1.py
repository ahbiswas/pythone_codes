a= float(input("Enter first number :"))
b= float(input("Enter second number :"))
c= input("Enter : +,-,*,/,%,^ :")
def calculate(a,b,c):
    if c=="+":
        return a+b
    elif c=="-":
        return a-b 
    elif c=="*":
        return a*b
    elif c=="/":
        if b!=0:
            return a/b 
        else :
            print("Wrong input : b=<0")
    elif c=="%":
        if b!=0:
            return a%b
        else:
            print("Wrong input")
    elif c=="^":
        return a**b
    else:
        print("Wrong input")
d=calculate(a,b,c)
print(d)