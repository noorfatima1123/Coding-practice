total=0
count=0
while True: 
    n=int(input("Enter a number: "))
    if n==0:
        break
    total=total+n
    count=count+1
print(f"Sum of all numbers is: {total}")
print(f"The total numbers entered were: {count}")
print(f"Average of the numbers is: {total/count}")
    




