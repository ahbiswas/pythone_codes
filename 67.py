def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
n=int(input("n:"))
if n<0:
    print("not possible")
else:
    f=fact(n)
    print("factorial is ", f)