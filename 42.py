input_str = input("Enter a string: ")
reversed_str = ""
index = len(input_str) - 1  
while index >= 0:
    reversed_str += input_str[index]
    index -= 1
print("Reversed string:", reversed_str)
if input_str == reversed_str:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
