def fibo(n):
    if n<2:
        return n
    else:
        return fibo(n-1)+fibo(n-2)
n=int(input("n:"))
for i in range(0,n):
    f=fibo(i)
    print(f,end=" ")