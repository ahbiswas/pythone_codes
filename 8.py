class ATM:
    def __init__(self):
        self.balance=1000.0
        self.running=True
    def menu(self):
        print("\n"+"-"*20)
        print("    ATM SIMULATION")
        print("-"*20)
        print("1. Balance Ckeak")
        print("2. Deposite")
        print("3. Withdraw")
        print("4. Exit")
    def balance_in(self):
        print(f"\nYour balance is : ${self.balance:.2f}")
    def deposite(self):
        try:
            amount = float(input("Enter Deposite amount $ :"))
            if amount>0:
                self.balance+=amount
                print(f"Successfully Deposited ${amount:.2f}")
                print(f"New total balance :${self.balance:.2f}")
            else:
                print("Invalid amount.")
        except ValueError:
            print("Invalid input! Enter a numeric value.")
    def withdraw(self):
        try:
            amount=float(input("\nEnter amount you withdraw $:"))
            if amount>0:
                if amount<=self.balance:
                    self.balance-=amount
                    print(f"Successful withdrwal ${amount:.2f}")
                    print(f"New balance: ${self.balance}")
                else:
                    print("Insufficient fund.")
                    print(f"Your balance :${self.balance:.2f}")
            else:
                print("Invalid input!")
        except ValueError:
            print("Invalid input! Enter a numeric ")
    def run(self):
        print("Welcome to Biswas bank of india.")
        while self.running:
            self.menu()
            try:
                choice = int(input("\nPlease seleact an option(1-4)"))
                if choice==1:
                    self.balance_in()
                elif choice==2:
                    self.deposite()
                elif choice==3:
                    self.withdraw()
                elif choice==4:
                    self.running=False
                    print("\nThankyou.Goodbye")
                else:
                    print("Invalid option. selsect 1-4")
            except ValueError:
                print("Invalid input!")
atm=ATM()
atm.run()


