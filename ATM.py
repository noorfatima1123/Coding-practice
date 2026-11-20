#38 mins
init_blnc=60000
new_blnc=0
while True:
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
            if init_blnc==50000:
                print("Withdrawal limit exceeded for today! Come back tomorrow!")
                break
   
             
           
    
