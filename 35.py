n=int(input("enter the number:"))
p=n
q=n
s=0
c=0
while p>0:
    c+=1
    p=p//10
while n>0:
    r=n%10
    s=s+r**c
    n=n//10
if q==s:
    print("angstrom number")
else:
    print("Not angstrom number")