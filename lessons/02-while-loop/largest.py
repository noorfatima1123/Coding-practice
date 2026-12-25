n = int(input("Enter a number: "))
largest=0

while n>0:

    dig=n%10
    if dig>largest:
        largest=dig
    n=int(n//10)
print(largest)


 
