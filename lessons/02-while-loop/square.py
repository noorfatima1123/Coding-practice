def main():
    print_square(4)

def print_square(size):
    for i in range(size):
        for j in range(size):
            #i dont want any new line after 1 #, i want it consectively
            print("#", end="")
        #I want a new line after 1 row
        print()

main()