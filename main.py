'''
WorkFlow of the program
1. Input - Enter choice (Rock, Paper, Scissors)
2. Computer - Randomly select choice (Rock, Paper, Scissors)
3. Compare - Compare user choice and computer choice
4. Output - Display result (Win, Lose, Draw)

Cases:
A - Rock 
Rock - Rock = Draw
Rock - Paper = paper Win 
Rock - Scissors = Rock Win

A - Paper 
Paper - Paper = Draw
Rock - Paper = Paper Win 
Paper - Scissors = Scissors Win

A - Scissors 
Scissors - Scissors = Draw
Rock - Scissors = Rock Win 
Paper - Scissors = Scissors Win
'''

import random
item_list = ["Rock", "Paper", "Scissors"]

user_choice = input("Enter your choice (Rock, Paper, Scissors): ")
comp_choice = random.choice(item_list)

print(f"User choice: {user_choice}")
print(f"Computer choice: {comp_choice}")

if user_choice == comp_choice:
    print("It's a Draw!")

elif user_choice == "Rock":
    if comp_choice  == "paper":
        print("Computer Wins!")
    else:
        print("User Wins!")

elif user_choice == "Paper":
    if comp_choice  == "Scissors":
        print("Computer Wins!")
    else:
        print("User Wins!")

elif user_choice == "Scissors":
    if comp_choice  == "Paper":
        print("User Wins!")
    else:
        print("Computer Wins!")