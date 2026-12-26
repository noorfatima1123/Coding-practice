#Ask for a full name from the command line (python name.py Noor Fatima) and print Hello, Noor Fatima, using slicing on sys.argv. (Hint: skip the first item.)
import sys
if len(sys.argv)<3:
    sys.exit("Too less aruguments")
elif len(sys.argv)>3:
    sys.exit("Too many arguments")
print("Hello!", sys.argv[1]+ " " + sys.argv[2])