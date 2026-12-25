next_id = 1
def main():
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
    
    while True:
        print("What action do you want to perform?")
        print("1. Add Member")
        print("2. Delete Member")
        print("3. Edit Member")
        print("4. Search a Member")
        print("5. Display all members")
        print("6. Exit")
        action=((input("Enter action number: ")))
        match action:
            case "1":
                add_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids)
            case "2":
                delete_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids)
            case "3":
                edit_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids)
            case "4":
                search_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids)
            case "5":
                display_all(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids)
            case "6":
                print("Goodbye!")
                break
            case _:
                print("Please enter a valid number")


#valid email
def is_valid_email(email):
    return "@" in email and email.endswith(".com") and " " not in email        
def get_email(prompt):
    while True:
        value=input(prompt).strip()
        if is_valid_email(value):
            return value
        print("Invalid email! Enter a valid email like ali@gmail.com") 



#valid phone
def is_valid_num(phone_num):
    return len(phone_num)==11 and phone_num.isdigit() and phone_num.startswith("0") and " " not in phone_num
    
def get_phone_num(prompt):
    while True:
        value=input(prompt).strip()
        if is_valid_num(value):
            return value
        print("Invalid phone number! Enter an 11-digit phone number that starts with 0")



#valid text
def input_text(prompt):
    while True:
        value=input(prompt).strip()
        if value and value.replace(" ","").isalpha():
            return value
        print("Invalid input! Please enter letters only")



#valid int
def input_int(prompt):
    while True:
        value=input(prompt).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Invalid input! Please enter digits only!")




#valid float
def valid_float(prompt):
    while True:
        value=input(prompt).strip()
        if value.replace(".", "", 1).isdigit() and float(value) > 0:
            return float(value)
        print("Invalid input! Please enter digits only!")


         
#add member
def add_member(names, genders, qualifications, cities, occupations, emails,
               ages, heights, weights, phone_nums, member_ids):
    global next_id

    n = input_int("How many family members do you want to add? ")

    for i in range(1, n + 1):
        print(f"\nMember {i}")
        name = input_text("Name: ")
        gender = input_text("Gender: ")
        qualification = input_text("Qualification: ")
        city = input_text("City: ")
        occupation = input_text("Occupation: ")
        email = get_email("Email: ")
        age = input_int("Age: ")
        height = valid_float("Height in feet: ")
        weight = valid_float("Weight in kg: ")
        phone = get_phone_num("Phone number: ")

        names.append(name)
        genders.append(gender)
        qualifications.append(qualification)
        cities.append(city)
        occupations.append(occupation)
        emails.append(email)
        ages.append(age)
        heights.append(height)
        weights.append(weight)
        phone_nums.append(phone)
        member_ids.append(next_id)
        print(f"Account created with ID {next_id}.")
        next_id += 1




#del member
def delete_member(names, genders, qualifications, cities, occupations, 
                  emails, ages, heights, weights, phone_nums, member_ids):
    if len(member_ids) == 0:
        print("No members to delete. Please add a member first!")
        return
    member_id=input_int("Enter member ID: ")
    if member_id not in member_ids:
        print("Member not found!")
        return
    
    index = member_ids.index(member_id)
    names.pop(index)
    genders.pop(index)
    qualifications.pop(index)
    cities.pop(index)
    occupations.pop(index)
    emails.pop(index)
    ages.pop(index)
    heights.pop(index)
    weights.pop(index)
    phone_nums.pop(index)
    member_ids.pop(index)

    print(f"Member {member_id} deleted.")




#edit member
def edit_member(names, genders, qualifications, cities, occupations, 
                emails, ages, heights, weights, phone_nums, member_ids):
    if len(member_ids) == 0:
        print("No members to edit. Please add a member first!")
        return
    member_id=input_int("Enter member ID: ")
    if member_id not in member_ids:
        print("Member not found!")
        return
    index = member_ids.index(member_id)
    print("\nWhat do you want to update?")
    print("1. Name")
    print("2. Gender")
    print("3. Qualification")
    print("4. City")
    print("5. Occupation")
    print("6. Email")
    print("7. Age")
    print("8. Height")
    print("9. Weight")
    print("10. Phone number")
    choice=(input("Enter an option: "))

    if choice=="1":
        names[index] = input("New name: ")
    elif choice=="2":
        genders[index] = input("New gender: ")
    elif choice=="3":
        qualifications[index] = input("New qualification: ")
    elif choice=="4":
        cities[index] = input("New city: ")
    elif choice=="5":
        occupations[index] = input("New Occupation: ")
    elif choice=="6":
        emails[index] = input("New Email: ")
    elif choice=="7":
        ages[index] = int(input("New Age: "))
    elif choice=="8":
        heights[index] = float(input("New Height: "))
    elif choice=="9":
        weights[index] = float(input("New Weight: "))
    elif choice=="10":
        phone_nums[index] = int(input("New Phone Number: "))
    else:
        print("Please enter a valid choice!")
        return
    print(f"Member {member_id} updated.")



#search member
def search_member(names, genders, qualifications, cities, occupations, 
                  emails, ages, heights, weights, phone_nums, member_ids):
    if len(member_ids) == 0:
        print("No members to search.Please add a member first!")
        return
    member_id=input_int("Enter member ID: ")
    if member_id not in member_ids:
        print("Member not found!")
        return
    index = member_ids.index(member_id)
    display_member(member_ids[index], names[index], genders[index],
                   qualifications[index], cities[index], occupations[index],
                   emails[index], ages[index], heights[index], weights[index],
                   phone_nums[index])



#display member
def display_member(member_id, name, gender, qualification, city, occupation,
                   email, age, height, weight, phone):
    print(f"\n--- Member {member_id} ---")
    print(f"Name: {name}")
    print(f"Gender: {gender}")
    print(f"Qualification: {qualification}")
    print(f"City: {city}")
    print(f"Occupation: {occupation}")
    print(f"Email: {email}")
    print(f"Age: {age}")
    print(f"Height: {height} ft")
    print(f"Weight: {weight} kg")
    print(f"Phone: {phone}")



#display all
def display_all(names, genders, qualifications, cities, occupations, 
                emails, ages, heights, weights, phone_nums, member_ids):
    if len(member_ids) == 0:
        print("No members yet.")
        return
    for i in range(len(member_ids)):
        print(f"\n--- Member {member_ids[i]} ---")
        print(f"Name: {names[i]}")
        print(f"Gender: {genders[i]}")
        print(f"Qualification: {qualifications[i]}")
        print(f"City: {cities[i]}")
        print(f"Occupation: {occupations[i]}")
        print(f"Email: {emails[i]}")
        print(f"Age: {ages[i]}")
        print(f"Height: {heights[i]} ft")
        print(f"Weight: {weights[i]} kg")
        print(f"Phone: {phone_nums[i]}")

main()

