def login_system():
    users={
        "ahbiswas" : "hasan@123",
        "ahbiswas123" : "biswas@123",
        "biswas@123" : "asif@123"
    }
    attampts=0
    max_attampts=3
    while attampts<max_attampts:
        print(f"\nAttampts {attampts+1}of {max_attampts}")
        username=input("Enter Username : ")
        password=input("Enter password : ")
        if username in users and users[username]==password:
            print(f"Login sucessful {username}")
            return True
        else:
            print("Invalid username or password.")
            attampts+=1
    print(f"Account Blocked .Too many attempts.")
    return False
#a=login_system()
#print(a)
if __name__=="__main__":
    login_system()
