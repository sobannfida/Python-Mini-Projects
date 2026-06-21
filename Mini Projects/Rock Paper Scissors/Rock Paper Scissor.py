import random
# def simple_version():
#     print("Rock , Paper & Scissor Game")
#     move_list = ["rock","paper","scissor"]
#     user_choice = input("Enter your move: ").lower()
#     if user_choice not in move_list:
#             print("Invalid Choice")
#             quit()
#     comp_choice = random.choice(move_list)
#     print(f"Your Move : {user_choice}\nComputer Move : {comp_choice}")
#     if user_choice == comp_choice:
#           print("Tie")
#     # Win Logic Simplified
#     elif (user_choice == 'rock' and comp_choice == 'scissor') or (user_choice == 'paper' and comp_choice == 'rock') or (user_choice == 'scissor' and comp_choice == 'paper'):
#         print("You Win")
#     else:
#           print("You Lose!")

def dict_version():
    print("Rock , Paper & Scissor Game")
    move_dict = {
        1:"Rock",
        2:"Paper",
        3:"Scissor"
    }
    user_choice = move_dict[int(input("1.Rock\n2.Paper\n3.Scissor\nEnter your move: "))]
    comp_choice = move_dict[random.randint(1,3)]
    print(f"Your Move : {user_choice}\nComputer Move : {comp_choice}")
    win_map = {
        "Rock":"Scissor",
        "Paper":"Rock",
        "Scissor":"Paper"
    }
    if user_choice not in move_dict:
        print("Invalid Move\n")
        again = input("Wanna try again? y\\n").lower()
        if again == 'y':
            dict_version()
        else:
            quit()

    if user_choice == comp_choice:
        print("Result: Tie")
    elif win_map[user_choice] == comp_choice:
        print("Result: You Win!")
    else:
        print("Result: You Lose!")
# game()
dict_version()
