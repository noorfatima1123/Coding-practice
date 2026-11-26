count=0
number=int(input("Enter a starting number: "))
if number<1:
    print("Enter a positive number greater than 1!")
steps=int(input("Enter a maximum number of steps: "))
while number>=1:
    if number%2==0:
        number=(number//2)
        print(f"The number was even and is transformed to {number}")
    else:
        number=(number*3)+1
        print(f"The number was odd and is transformed to {number}")
    count+=1
    if count>=steps:
        print("-1")
        break
    elif number==1:
        print(f"The number of steps are: {count}")
        print("You have reached 1!")
        break