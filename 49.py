class login_system :
    def registration(self):
        self.users={}
        self.n=int(input("How many users do you want to register? "))
        for i in range(self.n):
            print(f"\nRegister User {i+1}:")
            self.username = input("Enter username: ")
            self.password = input("Enter password: ")
            self.users[self.username] = self.password
        print(self.users)
class login_cheak(login_system) :
    def cheak(self):
        self.attampts=0
        self.max_attampts=3
        while self.attampts<self.max_attampts:
            print(f"\nAttampts {self.attampts+1}of {self.max_attampts}")
            self.username=input("Enter Username : ")
            self.password=input("Enter password : ")
            if self.username in self.users and self.users[self.username]==self.password:
                print(f"Login sucessful {self.username}")
                return True
            else:
                print("Invalid username or password.")
                self.attampts+=1
        print(f"Account Blocked .Too many attempts.")
        return False
ob=login_cheak()
ob.registration()
ob.cheak()
