#Use cowsay.trex to print a dinosaur saying a message from the command line.

import cowsay
import sys
if len(sys.argv)==2:
    cowsay.trex("hello, "+ sys.argv[1])