print("=== Basic Shell / Console Emulator ===")
print("Type 'help' for available commands.\n")
running = True
while running:
    command = input(">> ").strip().lower()  
    if command == "help":
        print("\nAvailable commands:")
        print(" help   - show this help message")
        print(" print  - print a custom message")
        print(" exit   - exit the shell")
        print(" info   - show shell information\n")
    elif command == "print":
        msg = input("Enter message to print: ")
        print("You said:", msg)
    elif command == "info":
        print("\nThis is a simple Python-based console emulator.")
        print("Created for Assignment 46 using loops and flags.\n")
    elif command == "exit":
        print("Exiting shell... Goodbye!")
        running = False  
    elif command == "":
        continue  
    else:
        print("Unknown command! Type 'help' to see available options.")
