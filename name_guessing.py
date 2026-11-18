secret_number=8

while True: 
    n=int(input("Guess the number: "))
    if n>secret_number:
        print("Too high")
    elif n<secret_number:
        print("Too low")
    else:
        print("Yes! You found the number!!")
