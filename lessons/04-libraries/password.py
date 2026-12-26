
import sys
import mylib

if len(sys.argv) == 1:
    length = 8
elif len(sys.argv) == 2:
    if not sys.argv[1].isdigit():
        sys.exit("Please enter a valid positive integer.")
    length = int(sys.argv[1])
else:
    sys.exit("Please provide only one password length.")

if length <= 0:
    sys.exit("Password length must be greater than zero.")

password = mylib.generate_password(length)

print(password)
