import random
import choices
print("Welcome to Rock Paper Scissors!")
print("Your choices are:\n 1. Rock\n 2. Paper\n 3. Scissors")
user_choice = int(input("What do you choose? "))
computer_choice = random.randint(1,3)

print(choices.choices[user_choice])
print("Computer chose:")
print(choices.choices[computer_choice])

if user_choice == computer_choice:
    print("Draw!")
elif user_choice == 1 and computer_choice == 3:
    print("You win!")
elif user_choice == 1 and computer_choice == 2:
    print("You lose!")
elif user_choice == 2 and computer_choice == 1:
    print("You win!")
elif user_choice == 2 and computer_choice == 3:
    print("You lose!")
elif user_choice == 3 and computer_choice == 2:
    print("You win!")
elif user_choice == 3 and computer_choice == 1:
    print("You lose!")