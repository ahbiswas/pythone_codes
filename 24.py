def fibo():
    n=int(input("Enter the number of terms : "))
    fib1=0
    fib2=1
    f=[]
    while len(f)!=n:
        if fib1%2==0:
            f.append(fib1)
        fib1,fib2=fib2,fib1+fib2
    print(f)
if __name__=="__main__":
    fibo()