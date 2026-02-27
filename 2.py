marks1,marks2,marks3,marks4,marks5=map(int,input("5 marks:").split())
a=[marks1,marks2,marks3,marks4,marks5]
b=0
for k in a :
    if k <35 :
        print("Fail :" ,k)
        b+=1
    else :
        pass
avg=sum(a)/len(a)
if b==0:
    if(avg>95):
        print("PASS & Grade is:A++ and average is :",avg)
    elif(avg>=85 ):
        print("PASS & Grade is:A+ and average is :",avg)
    elif(avg>=75 ):
        print("PASS & Grade is:C and average is :",avg)
    elif(avg>=55 ):
        print("PASS & Grade is:C and average is :",avg)
    elif(avg>=45 ):
        print("PASS & Grade is:C and average is :",avg) 
    elif(avg>=35 ):
        print("PASS & Grade is:D and average is :",avg)
else:
    print("Totally Fail")
