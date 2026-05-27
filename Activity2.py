import random
while True:
    user_action = input("Select an option Rock,Paper,Scissors : ")
    possible_action = ["rock","paper","scissors"]
    computer_action = random.choice(possible_action)
    print(f"\n You choose {user_action}, computer choose {computer_action}\n")
    if user_action == computer_action:
        print("It is a Tie")
    elif user_action == 'rock':
        if computer_action == 'scissors':
            print("You Win !!")
        else:
            print("The Computer Wins!")
    elif user_action == 'paper':
        if computer_action == 'rock':
            print("You Win !!")
        else:
            print("The Computer Wins!")
    elif user_action == 'scissors':
        if computer_action == 'paper':
            print("You Win!!")
        else:
            print("The Computer Wins!")
    play_again = input("Do you want to play_again? Yes or No : ")
    if play_again == 'No':
        break
    