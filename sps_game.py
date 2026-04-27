import random

def play_sps():
    choices = ["stone", "paper", "scissors"]

    print("\n=============================")
    print("   STONE - PAPER - SCISSORS  ")
    print("=============================")

    user_score = 0
    computer_score = 0

    while True:
        print("\nYour Score:", user_score, "| Computer Score:", computer_score)
        print("\nEnter your choice:")
        print("1. Stone")
        print("2. Paper")
        print("3. Scissors")
        print("4. Back to Main Menu")

        choice = input(">>> ").strip()

        if choice == "4":
            print("Returning to main menu...")
            break

        if choice not in ["1", "2", "3"]:
            print("Invalid choice! Please try again.")
            continue

        user_choice = choices[int(choice) - 1]
        computer_choice = random.choice(choices)

        print(f"\nYou chose     : {user_choice.upper()}")
        print(f"Computer chose: {computer_choice.upper()}")

        if user_choice == computer_choice:
            print("Result: IT'S A TIE! 🤝")
        elif (
            (user_choice == "stone" and computer_choice == "scissors") or
            (user_choice == "paper" and computer_choice == "stone") or
            (user_choice == "scissors" and computer_choice == "paper")
        ):
            print("Result: YOU WIN! 🎉")
            user_score += 1
        else:
            print("Result: COMPUTER WINS! 💻")
            computer_score += 1

    print(f"\nFinal Score => You: {user_score} | Computer: {computer_score}")
    if user_score > computer_score:
        print("Overall Winner: YOU! 🏆")
    elif computer_score > user_score:
        print("Overall Winner: COMPUTER 💻")
    else:
        print("Overall: It's a Draw!")