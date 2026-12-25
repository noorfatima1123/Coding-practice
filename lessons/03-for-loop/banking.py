next_account_number = 101


def main():
    account_numbers = []
    account_holders = []
    cnic_numbers = []
    phone_numbers = []
    emails = []
    account_types = []
    balances = []
    pins = []
    statuses = []
    transaction_histories = []

    while True:
        print("\n---- Bank Main Menu ----")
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
        action = input("Enter action number: ").strip()

        match action:
            case "1":
                open_new_account(account_numbers, account_holders, cnic_numbers,
                                 phone_numbers, emails, account_types, balances,
                                 pins, statuses, transaction_histories)
            case "2":
                close_account(account_numbers, account_holders, cnic_numbers,
                              phone_numbers, emails, account_types, balances,
                              pins, statuses, transaction_histories)
            case "3":
                edit_account(account_numbers, account_holders, cnic_numbers,
                             phone_numbers, emails, account_types, balances,
                             pins, statuses)
            case "4":
                search_account(account_numbers, account_holders, cnic_numbers,
                               phone_numbers, emails, account_types, balances,
                               pins, statuses)
            case "5":
                deposit(account_numbers, balances, pins, statuses,
                        transaction_histories)
            case "6":
                withdrawal(account_numbers, balances, pins, statuses,
                           account_types, transaction_histories)
            case "7":
                transfer(account_numbers, balances, pins, statuses,
                         account_types, transaction_histories)
            case "8":
                check_balance(account_numbers, balances, pins, statuses)
            case "9":
                view_statement(account_numbers, pins, statuses,
                               transaction_histories)
            case "10":
                display_all(account_numbers, account_holders, cnic_numbers,
                            phone_numbers, emails, account_types, balances,
                            statuses)
            case "11":
                apply_interest(account_numbers, balances, pins, account_types,
                               statuses, transaction_histories)
            case "12":
                change_pin(account_numbers, pins, statuses,
                           transaction_histories)
            case "13":
                print("Goodbye!")
                break
            case _:
                print("Please enter a valid number")


# ---------------- Helper functions ----------------

# valid email
def is_valid_email(email):
    return "@" in email and email.endswith(".com") and " " not in email


def get_email(prompt):
    while True:
        value = input(prompt).strip()
        if is_valid_email(value):
            return value
        print("Invalid email! Enter a valid email like ali@gmail.com")


# valid phone
def is_valid_num(phone_num):
    return len(phone_num) == 11 and phone_num.isdigit() and phone_num.startswith("0")


def get_phone_num(prompt):
    while True:
        value = input(prompt).strip()
        if is_valid_num(value):
            return value
        print("Invalid phone number! Enter an 11-digit phone number that starts with 0")


# valid cnic
def is_valid_cnic(cnic):
    return len(cnic) == 13 and cnic.isdigit()


def get_cnic(prompt):
    while True:
        value = input(prompt).strip()
        if is_valid_cnic(value):
            return value
        print("Invalid CNIC! Please enter a 13-digit CNIC number")


# valid PIN
def is_valid_pin(pin):
    return len(pin) == 4 and pin.isdigit()


def get_pin(prompt):
    while True:
        value = input(prompt).strip()
        if is_valid_pin(value):
            return value
        print("Invalid PIN! Please enter a 4-digit PIN")


def check_pin(index, pins, statuses):
    for attempt in range(3):
        pin = get_pin("Enter PIN: ")
        if pin == pins[index]:
            return True
        print(f"Incorrect PIN! {2 - attempt} attempts left.")
    statuses[index] = "blocked"
    print("Too many wrong attempts. Account is blocked!")
    return False


# valid account type
def is_valid_type(account_type):
    return account_type in ["savings", "current"]


def get_account_type(prompt):
    while True:
        value = input(prompt).strip().lower()
        if is_valid_type(value):
            return value
        print("Invalid account type! Enter savings or current.")


# valid balance
def is_valid_balance(balance, account_type):
    if account_type == "savings":
        return balance >= 500
    return balance >= 0


def get_balance(prompt, account_type):
    while True:
        value = input(prompt).strip()
        if value.replace(".", "", 1).isdigit():
            balance = float(value)
            if is_valid_balance(balance, account_type):
                return balance
        if account_type == "savings":
            print("Invalid balance! Savings needs at least 500.")
        else:
            print("Invalid balance! Enter 0 or more.")


# valid text
def input_text(prompt):
    while True:
        value = input(prompt).strip()
        if value and value.replace(" ", "").isalpha():
            return value
        print("Invalid input! Please enter letters only")


# valid int
def input_int(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Invalid input! Please enter a whole number greater than 0.")


# valid float (amount > 0)
def valid_float(prompt):
    while True:
        value = input(prompt).strip()
        if value.replace(".", "", 1).isdigit() and float(value) > 0:
            return float(value)
        print("Invalid input! Please enter a number greater than 0.")


# valid account: account number + blocked check + PIN. Returns index or None
def get_valid_account_index(account_numbers, pins, statuses):
    if len(account_numbers) == 0:
        print("No accounts yet. Please open an account first!")
        return None
    account_number = input_int("Enter account number: ")
    if account_number not in account_numbers:
        print("Account not found!")
        return None
    index = account_numbers.index(account_number)
    if statuses[index] == "blocked":
        print("This account is blocked!")
        return None
    if not check_pin(index, pins, statuses):
        return None
    return index


# calculate interest
def calculate_interest(index, account_types, balances, rate, statuses,
                       transaction_histories):
    if account_types[index] == "savings" and statuses[index] == "active":
        interest = balances[index] * rate / 100
        balances[index] += interest
        transaction_histories[index].append(
            f"Interest {interest} added. New balance: {balances[index]}")
        return interest
    return 0


# ---------------- Main features ----------------

# open new account
def open_new_account(account_numbers, account_holders, cnic_numbers,
                     phone_numbers, emails, account_types, balances,
                     pins, statuses, transaction_histories):
    global next_account_number
    quantity = input_int("How many accounts do you want to open? ")
    for i in range(1, quantity + 1):
        print(f"\nAccount {i}")
        account_holder = input_text("Name: ")
        account_type = get_account_type("Account type (savings/current): ")
        cnic_number = get_cnic("CNIC number: ")
        phone_number = get_phone_num("Phone number: ")
        email = get_email("Email: ")
        balance = get_balance("Opening balance: ", account_type)
        pin = get_pin("PIN (4 digits): ")

        account_numbers.append(next_account_number)
        account_holders.append(account_holder)
        account_types.append(account_type)
        cnic_numbers.append(cnic_number)
        phone_numbers.append(phone_number)
        emails.append(email)
        balances.append(balance)
        pins.append(pin)
        statuses.append("active")
        transaction_histories.append([f"Account opened with balance {balance}"])

        print(f"Account opened with number {next_account_number}.")
        next_account_number += 1


# close account
def close_account(account_numbers, account_holders, cnic_numbers,
                  phone_numbers, emails, account_types, balances,
                  pins, statuses, transaction_histories):
    index = get_valid_account_index(account_numbers, pins, statuses)
    if index is None:
        return

    closed_number = account_numbers[index]

    account_numbers.pop(index)
    account_holders.pop(index)
    cnic_numbers.pop(index)
    phone_numbers.pop(index)
    emails.pop(index)
    account_types.pop(index)
    balances.pop(index)
    pins.pop(index)
    statuses.pop(index)
    transaction_histories.pop(index)

    print(f"Account {closed_number} closed.")


# edit account info
def edit_account(account_numbers, account_holders, cnic_numbers,
                 phone_numbers, emails, account_types, balances, pins,
                 statuses):
    index = get_valid_account_index(account_numbers, pins, statuses)
    if index is None:
        return

    print("\nWhat do you want to edit?")
    print("1. Name")
    print("2. PIN")
    print("3. CNIC")
    print("4. Phone Number")
    print("5. Email")
    print("6. Account Type")
    choice = input("Enter an option: ").strip()

    match choice:
        case "1":
            account_holders[index] = input_text("New account holder name: ")
        case "2":
            pins[index] = get_pin("New PIN: ")
        case "3":
            cnic_numbers[index] = get_cnic("New CNIC: ")
        case "4":
            phone_numbers[index] = get_phone_num("New phone number: ")
        case "5":
            emails[index] = get_email("New email: ")
        case "6":
            new_type = get_account_type("New account type (savings/current): ")
            if not is_valid_balance(balances[index], new_type):
                print(f"Balance {balances[index]} is too low for a {new_type} account.")
                return
            account_types[index] = new_type
        case _:
            print("Please enter a valid choice!")
            return

    print(f"Account {account_numbers[index]} updated.")


# display one account (PIN is not shown)
def display_account(account_number, account_holder, cnic, phone_number, email,
                    account_type, balance, status):
    print(f"\n--- Account Number {account_number} ---")
    print(f"Name: {account_holder}")
    print(f"CNIC: {cnic}")
    print(f"Phone Number: {phone_number}")
    print(f"Email: {email}")
    print(f"Account Type: {account_type}")
    print(f"Balance: {balance}")
    print(f"Status: {status}")


# search account
def search_account(account_numbers, account_holders, cnic_numbers,
                   phone_numbers, emails, account_types, balances, pins,
                   statuses):
    index = get_valid_account_index(account_numbers, pins, statuses)
    if index is None:
        return
    display_account(account_numbers[index], account_holders[index],
                    cnic_numbers[index], phone_numbers[index], emails[index],
                    account_types[index], balances[index], statuses[index])


# display all accounts
def display_all(account_numbers, account_holders, cnic_numbers, phone_numbers,
                emails, account_types, balances, statuses):
    if len(account_numbers) == 0:
        print("No accounts yet. Please open an account first!")
        return
    for i in range(len(account_numbers)):
        display_account(account_numbers[i], account_holders[i],
                        cnic_numbers[i], phone_numbers[i], emails[i],
                        account_types[i], balances[i], statuses[i])


# deposit
def deposit(account_numbers, balances, pins, statuses, transaction_histories):
    index = get_valid_account_index(account_numbers, pins, statuses)
    if index is None:
        return
    amount = valid_float("Enter amount to deposit: ")
    balances[index] += amount
    transaction_histories[index].append(
        f"Deposited {amount}. New balance: {balances[index]}")
    print("Deposit successful! New balance is:", balances[index])


# withdraw
def withdrawal(account_numbers, balances, pins, statuses, account_types,
               transaction_histories):
    index = get_valid_account_index(account_numbers, pins, statuses)
    if index is None:
        return
    amount = valid_float("Enter amount to withdraw: ")
    remaining = balances[index] - amount
    if not is_valid_balance(remaining, account_types[index]):
        print("Insufficient balance (minimum balance rule).")
        return
    balances[index] -= amount
    transaction_histories[index].append(
        f"Withdrew {amount}. New balance: {balances[index]}")
    print("Withdrawal successful! New balance is:", balances[index])


# transfer
def transfer(account_numbers, balances, pins, statuses, account_types,
             transaction_histories):
    if len(account_numbers) < 2:
        print("At least 2 accounts are needed for a transfer.")
        return
    index1 = get_valid_account_index(account_numbers, pins, statuses)
    if index1 is None:
        return
    account_number2 = input_int("Enter the account number of receiver: ")
    if account_number2 not in account_numbers:
        print("Receiver account does not exist!")
        return
    if account_number2 == account_numbers[index1]:
        print("Sender and receiver accounts cannot be the same.")
        return
    index2 = account_numbers.index(account_number2)

    amount = valid_float("Enter amount to transfer: ")
    remaining = balances[index1] - amount
    if not is_valid_balance(remaining, account_types[index1]):
        print("Insufficient balance (minimum balance rule).")
        return

    balances[index1] -= amount
    balances[index2] += amount
    transaction_histories[index1].append(
        f"Sent {amount} to account {account_number2}. New balance: {balances[index1]}")
    transaction_histories[index2].append(
        f"Received {amount} from account {account_numbers[index1]}. New balance: {balances[index2]}")
    print("Transfer successful!")


# check balance
def check_balance(account_numbers, balances, pins, statuses):
    index = get_valid_account_index(account_numbers, pins, statuses)
    if index is None:
        return
    print(f"Your balance is: Rs.{balances[index]}")


# view statement
def view_statement(account_numbers, pins, statuses, transaction_histories):
    index = get_valid_account_index(account_numbers, pins, statuses)
    if index is None:
        return
    print(f"\n--- Statement for account {account_numbers[index]} ---")
    for line in transaction_histories[index]:
        print(line)


# apply interest
def apply_interest(account_numbers, balances, pins, account_types, statuses,
                   transaction_histories):
    index = get_valid_account_index(account_numbers, pins, statuses)
    if index is None:
        return
    rate = valid_float("Enter interest rate (%): ")
    interest = calculate_interest(index, account_types, balances, rate,
                                  statuses, transaction_histories)
    if interest == 0:
        print("No interest applied (only active savings accounts get interest).")
    else:
        print(f"Interest {interest} added. New balance: {balances[index]}")


# change PIN
def change_pin(account_numbers, pins, statuses, transaction_histories):
    index = get_valid_account_index(account_numbers, pins, statuses)
    if index is None:
        return
    new_pin = get_pin("Enter new PIN: ")
    if new_pin == pins[index]:
        print("Old PIN and new PIN cannot be the same!")
        return
    pins[index] = new_pin
    transaction_histories[index].append("PIN changed")
    print("PIN updated successfully!")


main()