balance=float(input("Enter your account balance: "))
transaction_type=str(input("Enter the transaction type (deposit or withdrawal): ")).lower()
transaction_amount=float(input("Enter the transaction amount: "))

match transaction_type:
    case "deposit":
        if transaction_amount<0:
            print("Not a valid ammount!")
        else:
            print("Transaction Successful")
    case "withdrawal":
        if transaction_amount<0 or transaction_amount>balance:
            print("Not a valid amount!")
        else:
            print("Transaction Successful")
    case _:
        print("Error")

