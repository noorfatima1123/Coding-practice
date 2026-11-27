correct_pin = 1498
attempts = 5
Iscorrect=False
float(balance)=10000
count=0
while True:
    pin = int(input("Enter a 4-digit pin: "))
    attempts-=1
    if len(str(pin))>4:
        print("Just enter 4 digits!")
        continue
    if attempts==0:
        print("You're out of attempts!")
        break
    if pin<0:
        print("Please enter a positive number")
        continue
    elif pin!=correct_pin:
        Iscorrect=False
        print("Wrong pin!")
    if pin==correct_pin:
        print("Select an action to perform: ")
        menu=input("1. View Balance\n 2. Deposit Amount\n 3. Exit: " )
        if menu== "1":
            print(balance)
        elif menu=="2":
            amount=float(input("Enter an amount to deposit: "))
            if amount<=0:
                print("Invalid amount")
                continue
            else:
                balance+=amount
            print(f"New balance is {balance}")
        elif menu== "3":
            Iscorrect=True
            break

