def prime():
    n1=int(input("Enter n1 : "))
    n2=int(input("Enter n2 : "))
    a=[]
    while n1!=n2:
        for i in range(n1,n1+1):
            d=0
            for j in range(1,i+1):
                if i%j==0:
                    d=d+1
            if d==2:
                a.append(n1)
            n1+=1
    print(a)
if __name__=="__main__":
    prime()