balance=5000

while True:
    print("Enter relevant number to choose an option:\n1. Check Balance", "2. Withdraw", "3. Exit", sep="\n")
    menu=input()
    if menu not in ("1", "2", "3"):
        print("Please enter a valid option")
    elif menu=="1":
        print(balance)
    elif menu=="2":
        amount=float(input("Enter a value to withdraw: "))
        if amount>balance or amount<=0:
            print("Please enter a valid amount!")
        else:
            balance-=amount
            print(f"Withdrawal successful! New balance is: {balance}") 
    elif menu=="3":
        print("Thank you!", end="")
        break

    
    
