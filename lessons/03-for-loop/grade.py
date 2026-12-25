subjects=int(input("Enter how many subjects are there: "))
total=0
for number in range(subjects):
    while True: 
        marks=int(input(f"Enter marks of subject {number+1} out of 100: "))
        if marks>100 or marks<0:
            print("Invalid marks!")
            continue
        else:
            total+=marks
            break
print(f"Total marks: {total}")
avg=total/subjects
print(f"Average of marks: {avg}")
percent=(total/(subjects*100))*100
if percent>=90 and percent<=100:
    print("Grade A")
elif percent>=80:
    print("Grade B")
elif percent>=70:
    print("Grade C")
elif percent>=60:
    print("Grade D")
else:
    print("Grade F")