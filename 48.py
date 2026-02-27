def prime(n):
    m=1
    a=[]
    while (m<=n):
        for i in range(m,m+1):
            d=0
            for j in range(1,i+1):
                if i%j==0:
                    d=d+1
            if d==2:
                a.append(m)
            m+=1
    return a

m=int(input("Enter the number: "))
c=prime(m)
print(c)