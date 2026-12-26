#Write a program that takes a name from the command line and prints how many characters it has, exiting with a message if no name is given.
import sys
sum=0
if len(sys.argv)<2:
    sys.exit("No arguments")
elif len(sys.argv)>2:
    sys.exit("Too many arguments")
else:
    for ch in range(len(sys.argv[1])):
        sum+=1

print(f"Total characters: {sum}")