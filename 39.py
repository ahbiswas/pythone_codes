n=int(input("Enter number of Elements : "))
a = []
for i in range(n):
    k=int(input())
    a.append(k)
for i in range(n):
    for j in range(0, n - i - 1):
        if a[j] > a[j + 1]:
            a[j], a[j + 1] = a[j + 1], a[j]
print("Sorted list:", a)
