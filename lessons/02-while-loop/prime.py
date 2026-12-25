n=int(input("Enter a number: "))
i=2
if n<=1:
    isPrime=False
else:
    isPrime=True
    while i<n:
        if n%i==0:
            isPrime=False
            break
        i += 1
if isPrime:
    print("The number is Prime")

else:
    print("The number is not Prime")
