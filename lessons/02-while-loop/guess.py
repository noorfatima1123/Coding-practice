#10 mins
secret_number=13
attempts=0
while True:
    n=int(input("Guess the number: "))     
    if n<1 or n>100:
        print("Out of range")
    else:
        attempts=attempts+1
        if attempts>=13:
            isCorrect=False
            print(isCorrect)
            print("You ran out of attempts!")
            break
        elif n>secret_number:
            print("Too high")
        elif n<secret_number:
            print("Too low")
        else:
            if n==secret_number:
                isCorrect=True
                break
           