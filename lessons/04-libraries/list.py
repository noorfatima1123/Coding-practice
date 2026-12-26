#Print the mean of a list of floats formatted to 2 decimal places.
import statistics
list=[]
for num in range(5):
    number=float(input("Enter a float: "))
    list.append(number)
mean=statistics.mean(list)
print(f"Mean: {mean:.2f}")
