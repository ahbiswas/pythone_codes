def fibo():
    n=int(input("enter n :"))
    fib1=0
    fib2=1
    f=[]
    for i in range(n):
        f.append(fib1)
        fib1,fib2=fib2,fib1+fib2
    print(f)
if __name__=="__main__":
    fibo()