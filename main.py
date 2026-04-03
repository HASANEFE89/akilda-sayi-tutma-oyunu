from game import generate_numbers, show_numbers, check_answer



def main():
    print("================================")
    print("   Welcome to the Memory Game!")
    print("================================\n")
    print("You will see 5 numbers for 3 seconds.")
    print("Then they disappear.")
    print("Type them back in the correct order.\n")
    input("Press Enter to start...\n")

    numbers = generate_numbers(5)
    show_numbers(numbers)


    raw = input("Enter the numbers (space-separated):\n> ").strip()

    if not raw:
        print("\nNo input entered. Game over.")
        return


    if check_answer(numbers, raw):
        print("\nCorrect! Great memory!")
    else:
        print("\nWrong! The numbers were:", " ".join(str(n) for n in numbers))


if __name__ == "__main__":
    main()