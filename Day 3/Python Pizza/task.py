print("Welcome to Python Pizza Deliveries!")
TOTAL=0
S=15
M=20
L=25
size=input("please enter the size of pizza that you want (S/M/L):")
add_pepperoni=input("do you want pepperoni(Y/N):")
if size == "S":
    if add_pepperoni=="Y":
        TOTAL=S+2
    else:
        TOTAL=S
elif size=="M":
    if add_pepperoni=="Y":
        TOTAL=M+3
    else:
        TOTAL=M
else:
    if add_pepperoni=="Y":
        TOTAL=L+3
    else:
        TOTAL=L
extra_cheese=input("do you want extra cheese(y/n):")
if extra_cheese=="y":
    TOTAL+=1
print("Your final bill is: $",TOTAL)
