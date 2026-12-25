n=int(input("Enter a number: "))
total=1
i=1
while i<=n:
    total=total*i
    i=i+1
print(f"{n}! = {total}")