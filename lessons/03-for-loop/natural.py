
while True:
    n=int(input("Enter a positive number: "))
    if n<0 or n==0:
        print("Invalid! Enter a positive number")
        continue
    else:
        total=0
        for i in range(1, n+1):
            total+=i
        print(f"Input: {n}")
        print(f"Output: {total}")
        



