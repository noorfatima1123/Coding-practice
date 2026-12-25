""" Ask for two values a and b. Swap them so that a holds the old b and vice versa, 
then print both. (Think: if you do a = b first, what happens to the old a? You’ll need a third variable.)"""
def main():
    a=int(input("Enter a number: "))
    b= int(input("Enter another number: "))
    a,b = swap(a,b)
    print(f"Now first number is {a}")
    print(f"And second number is {b}")
def swap(a, b):

    c=a
    a=b
    b=c
    return a,b

main()



