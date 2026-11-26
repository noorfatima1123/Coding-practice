number=int(input("Enter an initial number: "))

while True:
    if number>100 or number<-100:
        print(number)
        break
    command=input("Enter a command (inc, dec, double, reset, quit): ").lower()
    if command=="inc":
        number=number+1
        print(f"Here's your new number: {number}")
    elif command=="dec":
        number=number-1
        print(f"Here's your new number: {number}")
    elif command=="double":
        number=number*2
        print(f"Here's your new number: {number}")
    elif command=="reset":
        number=0
        print(f"Here's your new number: {number}")
    elif command=="quit":
        print(f"Your final number is: {number}")
        break

    
        






