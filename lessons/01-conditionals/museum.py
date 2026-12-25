#1min
#A museum offers free admission to children under 5 or seniors 
# aged 65 and older. Write a program that takes age as input and 
# prints whether the ticket is free.

age=int(input("Enter your age: "))
if age<=5 or age>=65:
    print("Free")
else:
    print("You have to pay")