
def main():
    n=int(input("How many family members do you have? "))
    if n<=0:
        print("Invalid entry!")
        return
    for i in range(1, n+1):
     
        name=input(f"Name of {i} family member: ")
        gender=input("Gender: ")
        qualification=input("Qualification: ")
        city=input("City: ")
        occupation=input("Occupation: ")
        email=input("Email: ")

        age=int(input("Age: "))
        height=float(input("Height in feet: "))
        weight=float(input("Weight in kg: "))
        phone_num=int(input("Phone number: "))
    for i in range(1, n+1):
        display(name, age, gender, qualification, height, weight, city, occupation, email, phone_num, i)


def display(name, age, gender, qualification, height, weight, city, occupation, email, phone_num, i):
        print(f"\n--- Member {i} ---")
        print(f"Name: {name}")
        print(f"Age: {age}")
        print(f"Gender: {gender}")
        print(f"Qualification: {qualification}")
        print(f"Height: {height}ft")
        print(f"Weight: {weight}kg")
        print(f"City: {city}")
        print(f"Occupation: {occupation}")
        print(f"Email: {email}")
        print(f"Phone: {phone_num}")

main()