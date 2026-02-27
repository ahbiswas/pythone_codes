def string_comprenion():
    n=input("Enter string : ")
    result=""
    count=1
    for i in range(1, len(n)):
        if n[i] == n[i-1]:
            count += 1
        else:
            result += n[i-1] + str(count)
            count = 1
    result += n[-1] + str(count)  
    print(result)

if __name__=="__main__":
    string_comprenion()
