def is_prime(n):
    if n <= 1:
        return False
    c=0
    for i in range(1,n+1):
        if n%i==0:
            c+=1
    if c==2:
        return True
    else :
        return False
test_numbers = [2, 3, 4, 5, 10, 13, 17, 20, 23]
print("Prime Number Check Results:")
for num in test_numbers:
    print(f"{num} → {is_prime(num)}")
