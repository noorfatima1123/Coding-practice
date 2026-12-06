next_account_number=101
def main():
    account_number=[]
    account_holders=[]
    cnic_numbers=[]
    phone_numbers=[]
    emails=[]
    account_types=[]
    balances=[]
    pins=[]
    statuses=[]
    transaction_histories=[]
    

while True:
        print("---- Bank Main Menu----")
        print("What action do you want to perform?")
        print("1. Open new account")
        print("2. Close account")
        print("3. Edit Account Info")
        print("4. Search Account")
        print("5. Deposit Money")
        print("6. Withdraw Money")
        print("7. Transfer Money")
        print("8. Check Balance")
        print("9. View Account Statement")
        print("10. Display all Accounts")
        print("11. Apply Interest")
        print("12. Change PIN")
        print("13. Exit")
        action=((input("Enter action number: ")))
        match action:
            case "1":
                
            case "2":
                
            case "3":
                
            case "4":
                
            case "5":

            case "6":

            case "7":

            case "8":

            case "9":

            case "10":

            case "11":

            case "12":
                
            case "13":
                print("Goodbye!")
                break
            case _:
                print("Please enter a valid number")


#Helper functions!
def is_valid_email(email):
    return "@" in email and email.endswith(".com") and " " not in email        
def get_email(prompt):
    while True:
        value=input(prompt).strip()
        if is_valid_email(value):
            return value
        print("Invalid email! Enter a valid email like ali@gmail.com") 

#valid phone
def is_valid_num(phone_num):
    return len(phone_num)==11 and phone_num.isdigit() and phone_num.startswith("0") and " " not in phone_num
    
def get_phone_num(prompt):
    while True:
        value=input(prompt).strip()
        if is_valid_num(value):
            return value
        print("Invalid phone number! Enter an 11-digit phone number that starts with 0")

#valid cnic
def is_valid_cnic(cnic):
    return len(cnic)==13 and cnic.isdigit() and " " not in cnic

def get_cnic(prompt):
    while True:
        value=input(prompt).strip()
        if is_valid_cnic(value):
            return value
        print("Invalid CNIC! Please enter a 13-digit CNIC number")

#valid PIN
def is_valid_pin(pin):
    return len(pin)==4 and pin.isdigit() and " " not in pin

def get_pin(prompt):
    while True:
        value=input(prompt).strip()
        if is_valid_pin(value):
            return value
        print("Invalid PIN! Please enter a 4-digit PIN")

#valid account type
def is_valid_type(account_type):
    return account_type in ["savings", "current"]

def get_account_type(prompt):
    while True:
        value=input(prompt).strip().lower()
        if value and value.replace(" ","").isalpha():
            return value
        print("Invalid input! Please enter a valid account type")

#valid balance
def is_valid_balance(balance, account_type):
    if account_type == "savings":
        return balance >= 500
    return balance >= 0
def get_balance(prompt, account_type):
    while True:
        value=input(prompt).strip()
        if value.replace(".", "", 1).isdigit() and float(value) > 0:
            balance= float(value)
        if is_valid_balance(balance, account_type):
            return balance
        if account_type=="savings":
            print("Invalid balance! Savings needs at least 500.")
        else:
            print("Invalid balance! Enter 0 or more.")
        
#valid text
def input_text(prompt):
    while True:
        value=input(prompt).strip()
        if value and value.replace(" ","").isalpha():
            return value
        print("Invalid input! Please enter letters only")



#valid int
def input_int(prompt):
    while True:
        value=input(prompt).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Invalid input! Please enter digits only!")




#valid float
def valid_float(prompt):
    while True:
        value=input(prompt).strip()
        if value.replace(".", "", 1).isdigit() and float(value) > 0:
            return float(value)
        print("Invalid input! Please enter digits only!")

def open_new_account(account_numbers, account_holders, cnic_numbers, phone_numbers, 
                     emails, account_types, balances, pins, statuses):
    quantity=int(input("How many accounts do you want to open? "))
    for i in range(1, 1+ quantity):
        account_holder=input_text("Name: ")
        account_type=is_valid_type("Enter an account type: ")
        cnic_number=is_valid_cnic("Enter CNIC number: ")
        phone_number=is_valid_num("Enter phone number: ")
        email=is_valid_email("Enter your email: ")
        balance=is_valid_balance("Enter your balance: ")
        pin=is_valid_pin("Enter you PIN: ")
        




