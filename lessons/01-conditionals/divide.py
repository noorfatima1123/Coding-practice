integer=int(input("Enter an integer: "))
if integer%3==0 and integer%5==0:
    print("Disible by 3 and 5")
elif integer%3==0:
    print("Divisble by 3")
elif integer%5==0:
    print("Divisble by 5")
else:
    print("Divisble by neither")

