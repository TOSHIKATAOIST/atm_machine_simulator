import json

FILE_NAME = "atm_data.json"


def load_data():
      with open(FILE_NAME, "r") as file:
          data = json.load(file)
      return data


def save_data(data):
      with open(FILE_NAME, "w") as file:
          json.dump(data, file, indent=4)


def checkbalance(data):
      print("\nACCOUNTHOLDER:", data["name"])
      print("CURRENT BALANCE:", data["balance"])


def depositcash(data):
       amount = float(input("ENTER THE AMOUNT TO BE DEPOSITED INTO YOUR ACCOUNT: "))
       if amount <= 0:
        print("AMOUNT MUST BE GREATER THAN ZERO!!!!!!")
        return
       data["balance"] += amount
       data["transactions"].append({"type": "DEPOSIT", "amount": amount})
       save_data(data)
       print("AMOUNT DEPOSITED SUCCESSFULLY!!")
       print("UPDATED BALANCE:", data["balance"])


def withdrawcash(data):
       amount = float(input("ENTER THE AMOUNT FOR WITHDRAWING FROM THE ACCOUNT: "))
       if amount <= 0:
        print("AMOUNT MUST BE GREATER THAN ZERO!!!!!!")
        return
       elif amount > data["balance"]:
        print("AMOUNT EXCEEDS CURRENT BALANCE ENTER DIFFERENT AMOUNT")
        return
       else:
          data["balance"] -= amount
          data["transactions"].append({"type": "WITHDRAW", "amount": amount})
          save_data(data)
          print("AMOUNT WITHDRAWAL SUCCESSFULL!!")
          print("UPDATED BALANCE:", data["balance"])


def main():
      data = load_data()
      print("------------------<<<PYTHON ATM>>>-----------------------")
      pin = int(input("ENTER THE PIN TO LOG IN TO YOUR ACCOUNT: "))
      if pin != data["pin"]:
          print("INCORRECT PIN!")
          return

      print("WELCOME!", data["name"])

      while True:
          print("\n----- ATM MENU -----")
          print("1. DEPOSIT")
          print("2. WITHDRAW")
          print("3. CHECK BALANCE")
          print("4. MINI TRANSACTIONS")
          print("5. EXIT")

          choice = input("ENTER YOUR CHOICE: ")

          if choice == "1":
              depositcash(data)
          elif choice == "2":
              withdrawcash(data)
          elif choice == "3":
              checkbalance(data)
          elif choice == "4":
             print(data["transactions"]) 
          elif choice == "5":
               print("THANKYOU!")
               break
          else:
            print("INCORRECT CHOICE! PLEASE TRY AGAIN")


main()
# FILE JSON OUTPUT:
# {
#     "name": "Rahul",
#     "pin": 1234,
#     "balance": 10900.0,
#     "transactions": [
#         {
#             "type": "DEPOSIT",
#             "amount": 1000.0
#         },
#         {
#             "type": "WITHDRAW",
#             "amount": 3600
#         },
#         {
#             "type": "WITHDRAW",
#             "amount": 2100.0
#         },
#         {
#             "type": "DEPOSIT",
#             "amount": 3000.0
#         }
#     ]
# # }