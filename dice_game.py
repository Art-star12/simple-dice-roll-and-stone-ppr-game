import random

def roll_dice():
    return random.randint(1, 6)

def play_dice():
    print("\n=============================")
    print("       DICE ROLL GAME        ")
    print("=============================")

    user_score = 0
    computer_score = 0
    rounds = 0

    while True:
        print("\nRounds Played:", rounds)
        print("Your Score:", user_score, "| Computer Score:", computer_score)
        print("\n1. Roll Dice")
        print("2. Back to Main Menu")

        choice = input(">>> ").strip()

        if choice == "2":
            print("Returning to main menu...")
            break
        elif choice == "1":
            input("Press ENTER to roll the dice... 🎲")

            user_roll = roll_dice()
            computer_roll = roll_dice()
            rounds += 1

            print(f"\nYou rolled     : {user_roll} 🎲")
            print(f"Computer rolled: {computer_roll} 🎲")

            if user_roll > computer_roll:
                print("Result: YOU WIN this round! 🎉")
                user_score += 1
            elif computer_roll > user_roll:
                print("Result: COMPUTER WINS this round! 💻")
                computer_score += 1
            else:
                print("Result: TIE! 🤝")
        else:
            print("Invalid choice! Try again.")

    print(f"\nFinal Score => You: {user_score} | Computer: {computer_score}")
    if user_score > computer_score:
        print("Overall Winner: YOU! 🏆")
    elif computer_score > user_score:
        print("Overall Winner: COMPUTER 💻")
    else:
        print("Overall: It's a Draw!")