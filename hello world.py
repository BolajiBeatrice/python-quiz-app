import random
# rock paper scissors game

game = ["rock", "paper", "scissors"]
player = input("Enter a game: rock, paper, scissors: ")
computer = random.choice(game)

if computer == player:
    print("It's a tie")
elif ((computer == "paper" and player == "scissors") or
      (computer == "scissors" and player == "rock") or
      (computer == "rock" and player == "paper")):
    print("Player wins")
else:
    print("Computer wins")
