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
next_id = 1
def add_member(): 
    global next_id 
    names.append(input("Name of family member: "))
    genders.append(input("Gender: "))
    qualifications.append(input("Qualification: "))
    cities.append(input("City: "))
    occupations.append(input("Occupation: "))
    emails.append(input("Email: "))
    ages.append(int(input("Age: ")))
    heights.append(float(input("Height in feet: ")))
    weights.append(float(input("Weight in kg: ")))
    phone_nums.append(int(input("Phone number: ")))
    member_ids.append(next_id)
    next_id+=1
            
    return names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids
def delete_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids):
    if len(member_ids) == 0:
        print("No members to delete.")
        return
    member_id=int(input("Enter member ID to delete: "))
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
def edit_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids):
    if len(member_ids) == 0:
        print("No members to delete.")
        return
    member_id=int(input("Enter member ID to edit: "))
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

def search_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids):
    if len(member_ids) == 0:
        print("No members to search.")
        return
    member_id=int(input("Enter member ID to search: "))
    if member_id not in member_ids:
        print("Member not found!")
        return
    index = member_ids.index(member_id)
    if index in member_ids():
        print(f"\n--- Member {member_id} ---")
        print(f"Name: {names[index]}")
        print(f"Gender: {genders[index]}")
        print(f"Qualification: {qualifications[index]}")
        print(f"City: {cities[index]}")
        print(f"Occupation: {occupations[index]}")
        print(f"Email: {emails[index]}")
        print(f"Age: {ages[index]}")
        print(f"Height: {heights[index]} ft")
        print(f"Weight: {weights[index]} kg")
        print(f"Phone: {phone_nums[index]}")



