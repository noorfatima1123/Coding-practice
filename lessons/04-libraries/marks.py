#Ask the user for 5 marks in a loop, store them in a list, and print the mean, median, and the highest and lowest values.
import statistics
marks=[]
for mark in range(1,6):
    score=int(input(f"Enter marks of subject {mark}: "))
    marks.append(score)
mean=statistics.mean(marks)
print(f"Mean: {mean}")
median=statistics.median(marks)
print(f"Median: {median}")
highest=max(marks)
print(f"Highest: {highest}")
lowest=min(marks)
print(f"Lowest: {lowest}")