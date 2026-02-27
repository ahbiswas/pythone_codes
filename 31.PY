def palindrom():
    n=int(input("Enter a number "))
    print(n)
    s=0
    t=n
    while n>0:
        r=n%10
        s=10*s+r
        n=n//10
    if t==s:
        print("Palindrom")
    else:
        print("Non-Palindrom")
if __name__=="__main__":
    palindrom()