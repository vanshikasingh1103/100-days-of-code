total=0
Y=0
y=0
print("Welcome to Python Pizza Deliveries!")
S=15
M=20
L=25
size = input("What size pizza do you want? S, M or L: ")
if size==S:
   total=S
elif size==M:
    total=M
else:
    total=L
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
if pepperoni==Y:
    Y=2
    if size==S:
        total1=total+Y
elif pepperoni==Y:
    Y=3
    if size==M or L:
        total1=total+Y
    else:
        total1=total
    extra_cheese = input("Do you want extra cheese? Y or N: ")
if extra_cheese==y:
    print("your total bill is",total+y)
else:
    print("your total bill is",total)
