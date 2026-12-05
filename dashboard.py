
                 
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
def add_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids): 
    global next_id 
    n=int(input("How many family members do you want to add? "))
    if n<=0:
        print("Invalid entry!")
        return
    for i in range(1, n+1):
        while True:
            names.append(input("Name of family member: "))
            has_digit=False
            for ch in name:
                if ch.isdigit():
                    has_digit=True
                    break
                if has_digit:
                    print("Name cannot contain a digit!")
            genders.append(input("Gender: "))
            for ch in gender:
                if ch.isdigit():
                    has_digit=True
                    break
                if has_digit:
                    print("Gender cannot contain a digit!")
            qualifications.append(input("Qualification: "))
            has_digit=False
            for ch in qualification:
                if ch.isdigit():
                    has_digit=True
                    break
                if has_digit:
                    print("Qualification cannot contain a digit!")
            cities.append(input("City: "))
            has_digit=False
            for ch in city:
                if ch.isdigit():
                    has_digit=True
                    break
                if has_digit:
                    print("City cannot contain a digit!")
            occupations.append(input("Occupation: "))
            has_digit=False
            for ch in occupation:
                if ch.isdigit():
                    has_digit=True
                    break
                if has_digit:
                    print("Occupation cannot contain a digit!")
            emails.append(input("Email: "))
            has_character=False
            for ch in email:
                if ch=="@":
                    has_character=True
                    break
                if not has_character:
                    print("Email must contain '@'")
                else:
                    emails.append(email)
            ages.append(int(input("Age: ")))
            if age.isdigit() and int (age)>0:
                ages.append(int(age))
                break
            print("Invalid age! Enter a whole number greater than 0.")
            heights.append(float(input("Height in feet: ")))
            if height.isdigit() and float(height)>0:
                heights.append(float(height))
                break
            print("Invalid height! Enter a number greater than 0.")
            weights.append(float(input("Weight in kg: ")))
            if weight.isdigit() and float(weight)>0:
                weights.append(float(weight))
                break
            print("Invalid weight! Enter a number greater than 0.")
            phone_nums.append(int(input("Phone number: ")))
            if phone_num.isdigit() and int(phone_num)>0 and len(phone_num)==11:
                phone_nums.append(int(phone_num))
                break
            print("Invalid phone number! Enter an 11-number phone number!")
        member_ids.append(next_id)
    next_id+=1
            
    return names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids
def delete_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids):
    if len(member_ids) == 0:
        print("No members to delete. Please add a member first!")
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
        print("No members to edit. Please add a member first!")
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
        print("No members to search.Please add a member first!")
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
def main():
    while True:
        print("What action do you want to perform?")
        print("1. Add Member")
        print("2. Delete Member")
        print("3. Edit Member")
        print("4. Search a Member")
        action=((input("Enter action number: ")))
        if action not in ["1", "2", "3", "4"]:
            print("Enter a valid number between 1-4")
            return
        match action:
            case "1":
                add_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids)
            case "2":
                delete_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids)
            case "3":
                edit_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids)
            case "4":
                search_member(names, genders, qualifications, cities, occupations, emails, ages, heights, weights, phone_nums, member_ids)
            case _:
                print("Please enter a valid number")
main()

