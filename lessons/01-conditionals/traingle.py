first=float(input("First side of triangle: "))
second=float(input("Second side of triangle: "))
third=float(input("Third side of triangle: "))

if (first+second>third) or (first+third>second) or (second+third>first):
    print("This is a valid traingle!")
else:
    print("This is not a valid traingle")