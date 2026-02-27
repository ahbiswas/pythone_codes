# Number to Words Converter (0-9999) using only if-elif-else
# No built-in functions or libraries for conversion

def number_to_words(n):
    if n == 0:
        return 'zero'
    
    ones = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten',
            'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen']
    
    tens = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety']
    
    if n < 20:
        return ones[n]
    elif n < 100:
        t = n // 10
        o = n % 10
        if o == 0:
            return tens[t]
        else:
            return tens[t] + ' ' + ones[o]
    elif n < 1000:
        h = n // 100
        rem = n % 100
        if rem == 0:
            return ones[h] + ' hundred'
        else:
            return ones[h] + ' hundred ' + number_to_words(rem)
    elif n < 10000:
        th = n // 1000
        rem = n % 1000
        if rem == 0:
            return ones[th] + ' thousand'
        else:
            return ones[th] + ' thousand ' + number_to_words(rem)

# Input and output
num = int(input("Enter an integer (0-9999): "))
print(number_to_words(num))
