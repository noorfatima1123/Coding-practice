#Make a list of 5 names, shuffle it, and print the shuffled list. (Note that shuffle changes the list in place and returns nothing.)
import random
names=["noor", "nehal", "zynah"]
random.shuffle(names)
for name in names:
    print(name)
