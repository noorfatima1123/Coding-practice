
def main():
    n=int(input("How many family members do you have? "))
    if n<=0:
        print("Invalid entry!")
        return
    name=[]
    gender=[]
    qualification=[]
    occupation=[]
    city=[]
    email=[]
    age=[]
    height=[]
    weight=[]
    phone_num=[]
    for i in range(1, n+1):
     
        name.append(input(f"Name of {i} family member: "))
        gender.append(input("Gender: "))
        qualification.append(input("Qualification: "))
        city.append(input("City: "))
        occupation.append(input("Occupation: "))
        email.append(input("Email: "))
        age.append(int(input("Age: ")))
        height.append(float(input("Height in feet: ")))
        weight.append(float(input("Weight in kg: ")))
        phone_num.append(int(input("Phone number: ")))
    for i in range(1, n+1):
        display(name[i], age[i], gender[i], qualification[i], height[i], weight[i], city[i], occupation[i], email[i], phone_num[i], i)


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