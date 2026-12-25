while True:
    n=int(input("Enter a positive number: "))
    if n<=0:
        print("Invalid! Enter a positive number")
        continue
    for i in range(1, n+1):
        print(i)