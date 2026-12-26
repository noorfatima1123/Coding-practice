#Install cowsay and make the cow say Hello, <name> using a name from the user.
import cowsay
import sys
if len(sys.argv)==2:
    cowsay.cow("hello, "+ sys.argv[1])