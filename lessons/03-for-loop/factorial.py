while True:
    n=int(input("Enter a number: "))
    if n<0:
        print("enter a positive number")
        continue
    total=1
    for i in range(n, 1, -1):
        total=total*i
    print(f"{n}! = {total}")