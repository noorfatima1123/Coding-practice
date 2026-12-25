num=int(input("Enter a number: "))
rev_num=""
if num<0:
    sign=-1
else:
    sign=1
num=abs(num)
while num>0:
    dig=num%10
    rev_num=rev_num*10+dig
    num=int(num/10)
if sign==-1:
    print(rev_num*sign)
else:
    print(rev_num)