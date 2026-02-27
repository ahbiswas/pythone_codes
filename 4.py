a,b,c=map(int,input("Enter three sides :").split())
if a+b>c and a+c>b and b+c>a :
    print("Valid")
    if a==b and b==c :
        print("Equilateral")
    elif (a==b and c !=a) or (a==c and b !=a) or (b==c and a !=b):
        print("Isosceles")
    else:
        print("Scalene")
else:
    print("Invalid")