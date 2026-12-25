#2 mins
#Ask the user for a word. If the length of the word is greater than 10, 
# print "Long word." If it is exactly 10, print "Perfect length." Otherwise, print "Short word."

word=str(input("Enter a word: ")).lower()
if len(word)>10:
    print("Long word")
elif len(word)==10:
    print("Perfect Length")
else:
    print("Short word")