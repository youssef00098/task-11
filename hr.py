def calc_b(s,pr):
    if pr == 5:
        return s*0.2
    elif pr > 3:
         return s*0.1
    else:
         return 0 
def calc_t(gs):
    if gs>7000:
        return gs * 0.15
    elif gs >3000 :
        return gs*0.1
    else:
        return 0

name = input("please enter your name:")
dep = input("please enter your department:")
while True:
    x= int(input("please enter your base salary:"))
    if x < 0 :
        print(" invalid rating")
    else:    
         break
while True:
    y = int(input(" please enter your performance rating:"))
    if not(x <0) and not (x>5):
        print(" invalid rating")
    else:    
         break  
bonus =calc_b(x,y)
tax = calc_t(x)  
print (f" payroll statment for { name}\n")
print(f"base salary is {x}EGP\n")
print(f"this month bonus is {bonus}EGP\n")
print(f"your taxe deduction is {tax}EGP\n")
print(f" your net salary is {x+bonus-tax}")
         


