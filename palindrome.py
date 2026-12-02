n=input("Enter a word: ").lower()
rev=""
for ch in n:
    rev=ch+rev
if rev==n:
    print("Palindrome")
else:
    print("Not a palindrome")