
def main():
    n=int(input("How many family members do you have? "))
    if n<=0:
        print("Invalid entry!")
        return
    """"
    names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids=get_input(n)
    for i in range(n):
        display(names[i], ages[i], genders[i], qualifications[i], heights[i], weights[i], cities[i], occupations[i], emails[i], phone_nums[i],member_ids[i])
    """
def get_input(n):
    names=[]
    genders=[]
    qualifications=[]
    occupations=[]
    cities=[]
    emails=[]
    ages=[]
    heights=[]
    weights=[]
    phone_nums=[]
    member_ids=[]
    for i in range(1, n+1):
        names.append(input(f"Name of {i} family member: "))
        genders.append(input("Gender: "))
        qualifications.append(input("Qualification: "))
        cities.append(input("City: "))
        occupations.append(input("Occupation: "))
        emails.append(input("Email: "))
        ages.append(int(input("Age: ")))
        heights.append(float(input("Height in feet: ")))
        weights.append(float(input("Weight in kg: ")))
        phone_nums.append(int(input("Phone number: ")))
        member_ids.append(i)
   
         
    return names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids


def display(name, age, gender, qualification, height, weight, city, occupation, email, phone_num, member_id):
        print(f"\n--- Member {member_id} ---")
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