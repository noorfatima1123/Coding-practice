character = str(input("Enter a character: ")).lower()
if len(character)!=1:
    print("Please enter one character only!")
elif character=='a' or character=='e' or character=='i' or character=='o' or character=='u':
    print("Vowel")
else:
    print("Consonant")