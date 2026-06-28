x = (input("do you know python:(y/n)")).lower()
p=0
b=0
if x == "y":
    p=1
z = int(input("how many years of experience do you have:"))  
y = input("did you go to any  boot camp:(y/n)").lower()  
if y == "y":
    b=1 
if p==1 and b==1 or z>=2 :
    print(" congrats you are accepted")
else:
    print(" you are not accepted")         