def gcd_lcm():
    a=int(input("Enter 1st number"))
    b=int(input("Enter 2nd number"))
    max_num= a if a>b else b
    while True:
        if max_num%a==0 and max_num%b==0 :
            print("LCM is : ", max_num)
            break
        max_num+=1
    g=1
    for i in range(1,a+1):
        if a%i==0 and b%i==0 :
            g=i
    print("GCD is : ",g)
if __name__=="__main__":
    gcd_lcm()