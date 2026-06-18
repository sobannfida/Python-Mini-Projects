import random
print("Rock , Paper and Scissor's Game")
# Takes Input 
user_choice = int(input("1.Rock\n2.Paper\n3.Scissor\n"))
# Computer's Choice
comp_choice = int(random.randrange(1,4))
move = {
    1 : "Rock",
    2 : "Paper",
    3 : "Scissor"
}

if user_choice == comp_choice:
    print("Tie")



print(f"User Move: {move[user_choice]}")
print(f"Computer Move: {move[comp_choice]}")