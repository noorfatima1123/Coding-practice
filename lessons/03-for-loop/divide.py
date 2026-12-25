while True:
    a=int(input("Enter a starting number: "))
    n=int(input("Enter an ending number: "))
    if a<=1:
        print("Enter a number greater than 1!")
        
    elif n<=a:
        print("2nd number should be greater than 1st number")
        
    else:
        for i in range(a, n+1, +1):
            if i%2==0 and i%3==0:
                print(f"Divisible by both 2 and 3: {i}")
            elif i%2==0:
                print(f"Divisible by 2: {i}")
            elif i%3==0:
                print(f"Divisible by 3: {i}")

        break