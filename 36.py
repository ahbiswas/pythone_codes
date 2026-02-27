n=int(input("enter number of elements  :"))
a=[]
b=[]
print('enter ',n,'elements')
for i in range(n):
    k=int(input())
    a.append(k)
print(a)
for i in range(n-1,-1,-1):
    b.append(a[i])
print(b)