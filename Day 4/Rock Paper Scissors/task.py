import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
list1=[rock,paper,scissors]
user_choice=int(input("type 0 for rock ,1 for paper,2 for scissors "))
print("you chose")
print(list1[user_choice])
computer_choice=random.randint(0,2)
print("computer chose")
print(list1[computer_choice])
if user_choice>3 or user_choice<0:
    print("invalid choice")
elif user_choice==0 and computer_choice==2:
    print("you won")
elif user_choice==2 and computer_choice==0:
    print("computer won")
elif user_choice>computer_choice==0:
    print("you won")
elif user_choice<computer_choice:
    print("computer won")
else:
    print("it is a draw")


