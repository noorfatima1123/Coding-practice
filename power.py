b=int(input("Enter a base: "))
p=int(input("Enter a power: "))
i=1
total=b
while i<p:
    total=total*b
    i=i+1
print(total)