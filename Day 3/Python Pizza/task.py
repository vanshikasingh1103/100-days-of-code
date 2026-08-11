print("Welcome to Python Pizza Deliveries!")
size=input("please enter the size of pizza that you want (S/M/L):")
add_pepperoni=input("do you want pepperoni(Y/N):")
extra_cheese=input("do you want extra cheese(Y/N):")
bill=0
if size == "S":
    bill+=15
elif size=="M":
    bill+=20
elif size=="L":
    bill+=25
else:
    print("Please enter either 'S','M' or 'L'.")
if add_pepperoni=="Y":
    if size == "S":
        bill+=2
    else:
        bill+=3
if extra_cheese=="Y":
    bill+=1
print("Your final bill is: $",bill)