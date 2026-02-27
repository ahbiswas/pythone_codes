a=["@", "$", "&", "_", "-", "#", "+", "*", "!", "%"]
max_attempts = 5
attempts = 0

valid_password = False

print("=== Password Strength Validator ===")

while attempts < max_attempts:
    password = input("\nEnter your password: ")
    attempts += 1

    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_special = any(ch in a for ch in password)
    long_enough = len(password) >= 8

    if has_upper and has_lower and has_digit and has_special and long_enough:
        print("\n Password is strong!")
        valid_password = True
        break
    else:
        print("\n Weak password! Please include:")
        if not long_enough:
            print("- At least 8 characters")
        if not has_upper:
            print("- At least one uppercase letter")
        if not has_lower:
            print("- At least one lowercase letter")
        if not has_digit:
            print("- At least one digit")
        if not has_special:
            print("- At least one special character")
        print(f"Attempts left: {max_attempts - attempts}")

if not valid_password:
    print("\n Too many invalid attempts. Access blocked!")
