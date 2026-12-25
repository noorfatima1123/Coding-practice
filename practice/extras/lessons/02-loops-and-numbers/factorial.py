n=int(input("Enter a number: "))
total=1
i=1
for i in range(n, 1, -1):
    total=total*i
print(f"{n}! = {total}")