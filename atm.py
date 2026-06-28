pin =1234
balance = 5000
x = int(input("enter your pin"))
if x != pin:
    print("wrong pin")
else:
    y = int(input(" please enter 1 if you want to withdraw or enter 2 to check balance"))
    if y==1 :
        b= int(input("how much do you want to withdraw: "))
        if b>5000 :
                print(" you dont have enough balance")
        else :
            print (f"prosses succeded your new balans is {balance - b }") 
    elif y==2:
        print(f"your balance is {balance}")               
    else:
        print(" error wrong number")            
        
    