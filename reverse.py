
num=int(input("Enter a number: "))
rev_num=0
while num>0:
    dig=num%10
    rev_num=rev_num*10+dig
    num=int(num/10)
print(rev_num)