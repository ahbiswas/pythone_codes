def to_binary(n):
    """Convert decimal to binary"""
    if n == 0:
        return "0"
    result = ""
    num = abs(n)
    while num > 0:
        result = str(num % 2) + result
        num = num // 2
    return "-" + result if n < 0 else result

def to_octal(n):
    """Convert decimal to octal"""
    if n == 0:
        return "0"
    result = ""
    num = abs(n)
    while num > 0:
        result = str(num % 8) + result
        num = num // 8
    return "-" + result if n < 0 else result

def to_hexadecimal(n):
    """Convert decimal to hexadecimal"""
    if n == 0:
        return "0"
    hex_digits = "0123456789ABCDEF"
    result = ""
    num = abs(n)
    while num > 0:
        result = hex_digits[num % 16] + result
        num = num // 16
    return "-" + result if n < 0 else result
num = int(input("Enter a decimal number: "))
print(f"Binary: {to_binary(num)}")
print(f"Octal: {to_octal(num)}")
print(f"Hexadecimal: {to_hexadecimal(num)}")