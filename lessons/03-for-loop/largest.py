numbers=[4, 8, 15, 42, 16, 23]
larg=0
for i in range(len(numbers)):
    if larg<numbers[i]:
        larg=numbers[i]
print(larg)