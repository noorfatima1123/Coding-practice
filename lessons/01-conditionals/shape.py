#30 minsAsk the user for a shape ("circle", "square", "rectangle"). 
# Use match to print the formula for the area of that shape. (e.g., "circle" -> "π * r^2").

def circle(r):
    return 3.14 * r * r

def square(s):
    return s * s

def rectangle(l, w):
    return l * w

def triangle(b, h):
    return 0.5 * b * h

def main():
    shape = input("Enter a shape: ").lower()
    if not shape.isalpha():
        print("Enter a valid shape")
    else:
        match shape:
            case "circle":
                r = float(input("Enter radius: "))
                print(f"The area of circle is: {circle(r)}")
            case "square":
                s = float(input("Enter length of one side: "))
                print(f"The area of square is: {square(s)}")
            case "rectangle":
                l = float(input("Enter length: "))
                w = float(input("Enter width: "))
                print(f"The area of rectangle is: {rectangle(l, w)}")
            case "triangle":
                b = float(input("Enter base: "))
                h = float(input("Enter height: "))
                print(f"The area of triangle is: {triangle(b, h)}")
            case _:
                print("Not included")

main()