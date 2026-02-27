input_string = input("Enter string :")
frequency = {}
for char in input_string:
    frequency[char] = frequency.get(char, 0) + 1
for char in sorted(frequency.keys()):
    print(f"{char}: {'*' * frequency[char]}")
