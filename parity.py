
even=0
odd=0
while True:
    n=int(input("Enter a number: "))
    if n==0:
        print(f"Total number of even numbers: {even}")
        print(f"Total number of odd numbers: {odd}")
        break
    if n<0:
        n= print("Enter a positive number!")
        continue
    else:
        sum=0
        while n>0:
            digits = (n % 10)
            sum = sum + digits
            n = int(n / 10)
        print(f"The sum of digits is: {sum}")
    if sum%2==0:
        even+=1
    else:
        odd+=1
    


        





        


