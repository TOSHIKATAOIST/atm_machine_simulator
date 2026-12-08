import sys 
class ATM:
    def __init__(self, pin, balance):
        self.pin = pin
        self.balance = balance

    def login(self):
        entered_pin = int(input("ENTER YOUR PINCODE TO LOGIN: "))

        if entered_pin == self.pin:
            print("YOU CAN ACCESS THE ATM MENU")
            print("WELCOME TO THE ATM MENU")
            self.menu()
        else:
            print("INVALID PIN! ACCESS DENIED")

    def menu(self):
        while True:
            print("\n----- ATM MENU -----")
            print("1. DEPOSIT")
            print("2. WITHDRAW")
            print("3. CHECK BALANCE")
            print("4. EXIT")

            user = int(input("WHAT PROCESS DO YOU WANT TO DO: "))

            if user == 1:
                print("WAIT A MINUTE!")
                self.deposit()

            elif user == 2:
                print("WAIT A MINUTE!")
                self.withdraw()

            elif user == 3:
                print("WAIT A MINUTE!")
                self.check1()

            elif user == 4:
                self.exited()
                sys.exit()

            else:
                print("INVALID CHOICE! PLEASE TRY AGAIN")

    def check1(self):
        print("DEAR CUSTOMER YOUR BALANCE IS:", self.balance)

    def deposit(self):
        amount = int(input("ENTER THE AMOUNT: "))

        if amount > 0:
            self.balance += amount
            print("TRANSACTION SUCCESSFUL!")
            print("AVAILABLE BALANCE IS:", self.balance)
        else:
            print("DEPOSIT MONEY SHOULD BE GREATER THAN ZERO")

    def withdraw(self):
        amount = int(input("ENTER THE AMOUNT: "))

        if amount > self.balance:
            print("INSUFFICIENT BALANCE!")
        elif amount <= 0:
            print("YOU CANNOT WITHDRAW THIS AMOUNT. PLEASE TRY AGAIN")
        else:
            self.balance -= amount
            print("TRANSACTION SUCCESSFUL!")
            print("AVAILABLE BALANCE IS:", self.balance)

    def exited(self):
        print("THANK YOU FOR USING OUR ATM!")
        

A1 = ATM(1234, 10000)

A1.login()
