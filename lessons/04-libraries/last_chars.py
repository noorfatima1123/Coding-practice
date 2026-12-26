#Print the last 3 characters of a word, and the word without its first and last characters.

import sys
sum=0
if len(sys.argv)<2:
    sys.exit("No arguments")
elif len(sys.argv)>2:
    sys.exit("Too many arguments")
word = sys.argv[1]
print(word[-3:])
print(word[1:-1])