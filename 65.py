def deig_sum():
    n=int(input("Enter the number :"))
    s=0
    while n>0:
        r=n%10
        s+=r
        n=n//10
    print(s)
if __name__=="__main__":
    deig_sum()