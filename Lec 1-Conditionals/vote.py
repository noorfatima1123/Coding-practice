#2 mins
#Write a program that takes a user's age as input. 
# If they are 18 or older, print You are eligible to vote.; 
# otherwise, print how many years they have to wait.

age=int(input("Enter your age: "))
if age>=18:
    print("You are eligible to vote.")
else:
    print(f"Still {18-age} left to for you to come of age!")
