"""
Ask for the marks of 3 subjects. Print the average, rounded to 2 decimals.
"""
subj1=float(input("What are the marks of subject 1 out of 100? "))
subj2=float(input("What are the marks of subject 2 out of 100? "))
subj3=float(input("What are the marks of subject 3 out of 100? "))

average=(subj1+subj2+subj3)/3
print(f"The average marks of 3 subjects are {average:.2f}")

