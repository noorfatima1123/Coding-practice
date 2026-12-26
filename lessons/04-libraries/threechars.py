#Print the first 3 characters of a word the user types.
import sys
sum=0
if len(sys.argv)<2:
    sys.exit("No arguments")
elif len(sys.argv)>2:
    sys.exit("Too many arguments")
print(sys.argv[1][:3])

