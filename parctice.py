text = "python is fun and programming is great"
vowel=0
rev=""
rev1=input("Enter a word: ")
for i in range(len(text)):
    if text[i] in "aeiou":
        vowel+=1
    rev=(text[i]+rev).strip()
for ch in rev1:
    if ch==" ":
        rev1=rev1.replace(" ", "")

print(rev1)
print(vowel) 
print(rev) 