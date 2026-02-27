def Bill(n):
    try: 
        if n<=100:
            return 2*n
        elif n<=200:
            return 200+(n-100)*3
        elif n<=400:
            return 500+(n-200)*5
        elif n>400:
            return 1500+(n-400)*8+300
        else:
            return "Invalid"
    except ValueError:
        return "Inter positive Integer."
n=int(input("Enter to total unit :"))
a=Bill(n)
print(a)
