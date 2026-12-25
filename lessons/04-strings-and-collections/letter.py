word=input("Enter a word: ")
letter=input("Enter a letter: ")
count=0
for i in range(len(word)):
    if word[i]==letter:
        count+=1
print(count)