a=[]
for i in range(9):
    k=int(input(f"enter{i+1}th number"))
    a.append(k)
print(a)
for i in range(1,10):
    count=0
    for j in a:
        if i==j:
            count+=1
if count !=1:
    print("InValid Suduku")
else:
    print("Valid Suduku")