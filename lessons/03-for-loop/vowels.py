vowel=0
n=input("Enter a word: ").lower()
for i in range(len(n)):
    if n[i]=="a" or n[i]=="e"or n[i]=="i"or n[i]=="o"or n[i]=="u":
        vowel+=1
print(vowel)