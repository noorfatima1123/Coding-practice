#Write a program that prints Hello, <name>, where the name is given in the command line: python hello.py Noor.
import sys
if len(sys.argv)<2:
    sys.exit("Too less aruguments")
elif len(sys.argv)>2:
    sys.exit("Too many arguments")
print("Hello!", sys.argv[1])