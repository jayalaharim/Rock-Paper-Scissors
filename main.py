import random

print("====== ROCK PAPER SCISSORS ======")
print("0 -> Rock")
print("1 -> Paper")
print("2 -> Scissors")

choices = ["Rock", "Paper", "Scissors"]

while True:
    try:
        user = int(input("\nEnter your choice (0-2): "))

        if user < 0 or user > 2:
            print("Invalid Choice!")
            continue

        computer = random.randint(0, 2)

        print("\nYour Choice     :", choices[user])
        print("Computer Choice :", choices[computer])

        if user == computer:
            print("Result : Match Draw!")

        elif (user == 0 and computer == 2) or \
             (user == 1 and computer == 0) or \
             (user == 2 and computer == 1):
            print("Result : You Win!")

        else:
            print("Result : Computer Wins!")

        play_again = input("\nPlay Again? (y/n): ").lower()

        if play_again != "y":
            print("\nThanks for Playing!")
            break

    except ValueError:
        print("Please enter only numbers (0,1,2).")