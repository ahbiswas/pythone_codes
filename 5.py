import string
spactial_chrac = ["@", "$", "&", "_", "-", "#", "+", "*", "!", "%"]
capital_letters = list(string.ascii_uppercase)
small_letter = list(string.ascii_lowercase)
natural_numbers = list("0123456789")  # Convert to strings
def strong_pass(password):
    count_sp = 0
    count_ca = 0
    count_sm = 0
    count_na = 0
    if len(password) < 8:
        return "Password is too small. Minimum 8 characters required."
    else:
        for k in list(password):
            if k in spactial_chrac:
                count_sp = 1      
            if k in capital_letters:
                count_ca = 1      
            if k in small_letter:
                count_sm = 1     
            if k in natural_numbers:
                count_na = 1 
        total_count = count_sp + count_ca + count_sm + count_na
        if total_count == 4:  
            return "Strong Password"
        else:
            missing = []
            if count_sp == 0: missing.append("Special Character")
            if count_ca == 0: missing.append("Capital Letter")
            if count_sm == 0: missing.append("Small Letter")
            if count_na == 0: missing.append("Number")
            return f"Weak Password - Missing: {', '.join(missing)}"
p = input("Enter your password: ")
passw = strong_pass(p)
print(passw)