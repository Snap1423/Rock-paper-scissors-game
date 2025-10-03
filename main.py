import random

print("="*50)
print("Welcome to Rock, Paper, Scissors Game")
print("="*50)

def play():
    user = input("Enter a choice: ").lower()
    options = ["rock","paper","scissors"]
    computer = random.choice(options)

    print(f"Computer Chose: {computer}")

    if user == computer:
        print("It's a tie!")
    elif(user == "rock" and computer == "scissors") or \
        (user == "paper" and computer == "rock") or \
        (user == "scissors" and computer == "paper"):
        print("you win🎉🎉🎉")
    else:
        print("Computer wins!🎉🎉")

play()   

while True:
    again = input("Do you wish to continue? Type (y/n): ").lower()

    if again == "y":
        play()
    else:
        print("Thank you for playing this game....Goodbye! 👋👋👋")
        break



