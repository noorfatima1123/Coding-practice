#38 mins
init_blnc=6000
limit=0
new_blnc=0
while limit<=10:
    entry=input("Enter an amount to withdraw (type done to finish withdrawal! )").lower()
    if entry=="done":
        break
    else:
        entry=float(entry)
        if entry>init_blnc or entry<0:
            print("Invalid amount!")
        elif entry==0:
            print(f"No amount withdrawn. New balance is {init_blnc}")
        else:
            new_blnc=init_blnc-entry
            print(f"Amount withdrawn successfully! New balance is: {new_blnc}")
            init_blnc=new_blnc
    limit=limit+1
    if limit==10:
        print("Limit exceeded for today!")
        break
             
           
    
