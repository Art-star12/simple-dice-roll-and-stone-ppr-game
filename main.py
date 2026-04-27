from game_package import play_sps, play_dice

def main():
    while True:
        print("\n==============================")
        print("       MINI GAME CENTER       ")
        print("==============================")
        print("1. Stone - Paper - Scissors")
        print("2. Dice Roll Game")
        print("3. Exit")
        print("------------------------------")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            play_sps()
        elif choice == "2":
            play_dice()
        elif choice == "3":
            print("\nThanks for playing! Goodbye! 👋")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()