# 2min
#Prompt the user for the current temperature in Celsius. 
# Use an elif chain to print Freezing (< 0), Cold (0–15), Warm (16–30), or Hot (> 30).

temp=float(input("Enter temperature in Celsius: "))
if temp<0:
    print("Freezing")
elif temp>=0 and temp<=15:
    print("Cold")
elif temp<=30:
    print("Warm")
else:
    print("Hot")