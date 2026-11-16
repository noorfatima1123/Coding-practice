#4 minutes
#You are organizing seating in rows of 4. 
# Write a program that takes the total number of people and uses % 4 
# to calculate how many people will be left over in an incomplete row.
def main():
    seat=int(input("Enter the number of people: "))
    if seat%4==0:
        print("Seat confirmed")
    else:
        remaining_people= people(seat)
        print(f"The remaining people are: {remaining_people} ")

def people(seat):

    remaining_people=seat%4
    return remaining_people
main()