
maths = float(input("Enter the marks in Mathematics: "))
english = float(input("Enter the marks in English: "))
cs = float(input("Enter the marks in Computer Science: "))
physics = float(input("Enter the marks in Physics: "))
chemistry = float(input("Enter the marks in Chemistry: "))

if (maths < 0 or maths > 100 or
    english < 0 or english > 100 or
    cs < 0 or cs > 100 or
    physics < 0 or physics > 100 or
    chemistry < 0 or chemistry > 100):
    print("Marks must be between 0 and 100")
else:
    total = maths + english + cs + physics + chemistry
    percentage = (total / 500) * 100

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "F"

    if (maths >= 40 and english >= 40 and cs >= 40
            and physics >= 40 and chemistry >= 40
            and percentage >= 50):
        result = "Pass"
    else:
        result = "Fail"


    print(f"Total Marks: {total}/500")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")
    print(f"Result: {result}")
   