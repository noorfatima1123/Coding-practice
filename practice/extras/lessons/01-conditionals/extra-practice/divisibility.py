while True:
    n=int(input("Enter a number: "))
    if n<=1:
        print("Enter a number greater than 1!")
        continue
    else:
        for i in range(1, n, +1):
            if i%3==0 and i%5==0:
                print(i)
        break
            




