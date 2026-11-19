password = "python123"
n = str(input("Enter the password: "))
while True:
    if n!=password:
        n = str(input("Wrong Password! Enter password again: "))
    else:
        print("Access Granted")
        break