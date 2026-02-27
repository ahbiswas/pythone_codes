def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
print("Greatest of (10, 25, 15):", greatest_of_three(10, 25, 15))
print("Greatest of (7, 3, 9):", greatest_of_three(7, 3, 9))
print("Greatest of (12, 12, 8):", greatest_of_three(12, 12, 8))
print("Greatest of (5, 5, 5):", greatest_of_three(5, 5, 5))
