students = [
    "Ali",
    "Ahmed",
    "Sara",
    "Ayesha",
    "Hassan",
    "Fatima",
    "Usman",
    "Zainab",
    "Bilal",
    "Hira",
    "Hamza",
    "Maryam",
    "Daniyal",
    "Iqra",
    "Abdullah",
    "Maham",
    "Huzaifa",
    "Laiba",
    "Saad",
    "Sana",
    "Taha",
    "Anaya",
    "Omar",
    "Amna",
    "Rayan"
]
present=0
absent=0
for i in range (len(students)):
    while True:
        student = input(f"{i+1}. {students[i]:} ").upper()
        if student=="P":
            present+=1
            break
        elif student=="A":
            absent+=1
            break
        else:
            print("Only enter P or A")
            continue
     
print(f"Total students present: {present}")
print(f"Total students absent: {absent}")


