threshold=70
current_streak=0
best=0
while True:
    score=int(input("Enter a score between 1-100: "))
    
    if score==-1:
        print(f"The best streak is {best}")
        break
    elif score<1 or score>100:
        print("Invalid score!")
        continue
    elif score>=threshold:
        current_streak+=1
        if current_streak>best:
            best=current_streak
    elif score<threshold:
        current_streak=0
        
        

    
