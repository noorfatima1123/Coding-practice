space=0
n=input("Enter a sentence: ").lower()
for i in range(len(n)):
    if n[i]==" ":
        space+=1
print(space)