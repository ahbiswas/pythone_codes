
n = int(input("Enter a positive integer: "))
if n <= 0:
    print("Please enter a positive integer!")
else:
    print("\nCollatz Sequence:")
    count = 0 
    while n != 1:
        print(n, end=" --> ")
        if n % 2 == 0:  
            n = n // 2
        else:             
            n = 3 * n + 1
        count += 1
    print("1")  
    print(f"\nTotal iterations: {count}")
