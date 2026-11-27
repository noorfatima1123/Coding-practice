attempts=0
i=0
while True:
    password=input("Enter a password: ")
    attempts+=1
    if len(password)<8:
        print("Password must be 8 characters long!")
        continue
    elif password=="password" or password=="12345678":
        print("Too easy! Please enter a strong password!")
        continue
    elif len(password)>=8:
        while i<len(password):
            isDigit=False
            isAlphabet=False
            isCharacter=False
            ch=password[i]
            if ch>='0' and ch<='9':
                isDigit=True
            elif (ch>='a' and ch<='z') or (ch>='A' and ch<='Z'):
                isAlphabet=True
            else:
                isCharacter=True
            i+=1
        if isDigit==True and isAlphabet==True and isCharacter==True:
            print("Password saved!")
            break
        else:
            print("Password must contain atleast 1 digit and 1 special character along with alphabets")   
        if attempts>=5:
            print("None")
            break

   
