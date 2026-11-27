#3 business days+1 sarkari chutti
base_fare=3000
fare=0
i=0
total=0
while True:
    age=int(input("Enter age: "))
    if age==0:
        if i<5:
            print(f"Your fare has been discounted due to {i} people. New fare is Rs. {total}")
        elif i>=5:
            discount=(10/100)*total
            total=total-discount
            print(f"Your fare has been discounted due to {i} people. New fare is Rs. {total}")
        break       
    else:
        if age<5 and age>0:
            print("Ride is free")
            fare=0
        elif age>=60:
            fare=base_fare-((30/100)*base_fare)
            print(f"Your fare is Rs. {fare}")
        else:
            print("Your fare is Rs. 3000")
            fare=base_fare
        i=i+1
        total=total+fare
        
        

