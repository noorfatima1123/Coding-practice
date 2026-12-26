#Print all the command-line arguments given, one per line. (What is stored in sys.argv[0]?)
import sys

for name in range (len(sys.argv)):
    print(sys.argv[name])
