#Write a program that takes two numbers from the command line and prints their sum. 
import sys
if len(sys.argv)<3:
    sys.exit("Too less aruguments")
elif len(sys.argv)>3:
    sys.exit("Too many arguments")
else:
    sum=int(sys.argv[1])+int(sys.argv[2])
    print(sum)