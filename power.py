power=1
base=int(input("Enter a base number: "))
exponent=int(input("Enter the exponent: "))
for i in range(exponent):
    power=power*base
print(f"Power: {power}")
