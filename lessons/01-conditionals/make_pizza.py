"""
Define a function called make_pizza() that takes a size argument, 
but set a default value of "medium" if no size is provided. 
Test it by calling it once with a size, and once without.
"""
def make_pizza(size="medium"):
    print(f"The size of the pizza is {size}")

make_pizza("medium")
make_pizza()