print("hello")
x = int(input("please enter the amount"))
if x<100:
    print(f"your discount is 0% and your amount is {x}")
elif x >100 and x<500:
    print(f"your discount is 10% and your amount is {float(x-(x*0.1))}")
else:
    print(f"your discount is 20% and your amount is {float(x-(x*0.2))}")    
        