num = int(input("Enter a number: "))
num=abs(num)
count = 0
if num==0:
    count=1
    print(f"Number of digits: {count}")
else:
    while num > 0:
        num = int(num / 10)
        count += 1
    print(f"Number of digits: {count}")