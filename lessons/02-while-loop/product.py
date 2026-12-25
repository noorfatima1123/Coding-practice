n=int(input("Enter a number: "))
product=1
while n>0:
    dig=n%10
    product=product*dig
    n=int(n/10)
print(product)
