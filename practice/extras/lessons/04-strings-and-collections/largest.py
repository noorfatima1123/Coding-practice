list=[4, 8, 15, 16, 23, 42]
for i in range(len(list)):
    if list[i]>list[i-1]:
        larg=list[i]
print(larg)