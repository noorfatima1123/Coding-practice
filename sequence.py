
while True:
    number=int(input("Enter a starting number: "))
    steps=int(input("Enter a maximum number of steps: "))
    if number<1 and steps>1:
        print("Enter numbers greater than 1!")
        continue
    if number==1:
        print("You have reached 1. The number of steps are 0.")
        break
    count=0

    while number>=1:
        if number%2==0:
            number=(number//2)
            print(f"The number was even and is transformed to {number}")
        else:
            number=(number*3)+1
            print(f"The number was odd and is transformed to {number}")
        count+=1
        if number==1:
            print(f"The number of steps are: {count}")
            print("You have reached 1!")
            break
        elif count>=steps:
            print("-1")
            break
        