init_blnc=60000
new_blnc=0
limit=0
while True:
    entry=input("Enter an amount to withdraw (type done to finish withdrawal! )").lower()
    if entry=="done":
        break
    entry=float(entry)
    if entry>init_blnc or entry<0:
        print("Invalid amount!")
    elif entry==0:
        print(f"No amount withdrawn. New balance is {init_blnc}")
    if limit+entry>10000:
            print(f"Limit exceeded!")
    else:
            new_blnc=init_blnc-entry
            limit=limit+entry
            print(f"Amount withdrawn successfully! New balance is: {new_blnc}")
            init_blnc=new_blnc





"""
init_blnc = 60000
new_blnc = 0
daily_withdrawl = 0
daily_limit = 10000

while True:
    entry = input("Enter an amount to withdraw (type done to finish withdrawal! )").lower()
    if entry == "done":
        break

    entry = float(entry)
    if entry > init_blnc or entry < 0:
        print("Invalid amount!")
    elif entry == 0:
        print(f"No amount withdrawn. New balance is {init_blnc}")
    elif daily_withdrawl + entry > daily_limit:
        remaining = daily_limit - daily_withdrawl
        print(f"Daily withdrawal limit exceeded! Remaining daily limit: {remaining}")
    else:
        new_blnc = init_blnc - entry
        daily_withdrawl += entry
        init_blnc = new_blnc
        remaining = daily_limit - daily_withdrawl
        print(f"Amount withdrawn successfully! New balance is: {new_blnc} and your remaining daily limit is {remaining}")
"""
        
        

   
             
           
    
