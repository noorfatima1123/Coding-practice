""""
Create a variable x = 10 at the top of your file. 
Inside a function named change_x(), create a new variable x = 5 and print it. After calling the function, print x outside the function again. Notice how the outside x remains 10 (this demonstrates local vs. global scope!).
"""
x =10
def change_x():
    x =5
print(x)