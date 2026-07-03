import random
import os

choices = ["stone", "paper", "scissors"]

# Load High Score
if os.path.exists("highscore.txt"):
    with open("highscore.txt", "r") as file:
        data = file.read()
        if data == "":
            high_score = 0
        else:
            high_score = int(data)
else:
    high_score = 0

print("❤️ Welcome to Stone Paper Scissors 🫡")
print("Current High Score:", high_score)

while True:

    print("\nChoose Game Mode")
    print("1. Best of 3")
    print("2. Best of 5")
    print("3. Best of 10")

    option = input("Enter your choice (1/2/3): ")

    if option == "1":
        rounds = 3
    elif option == "2":
        rounds = 5
    elif option == "3":
        rounds = 10
    else:
        print("Invalid Option!")
        continue

    user_score = 0
    robot_score = 0

    for round_number in range(1, rounds + 1):

        print(f"\n========== Round {round_number} ==========")

        user = input("Choose Stone, Paper or Scissors: ").lower()

        if user not in choices:
            print("❌ Invalid Choice!.Please enter Stone,Paper or Scissors")
            continue
            
        robot = random.choice(choices)

        print("🤖 Robot Chose:", robot)

        if user == robot:
            print("🤝 It's a Draw!")
            user_score +=1
            robot_score +=1

        elif (user == "stone" and robot == "scissors") or \
             (user == "paper" and robot == "stone") or \
             (user == "scissors" and robot == "paper"):

            print("🌟You Won This Round!")
            user_score += 2

        else:
            print("🤣 Robot Won This Round!")
            robot_score += 2

        print("----------------------------")
        print("Your Score :", user_score)
        print("Robot Score:", robot_score)

    print("\n========== FINAL RESULT ==========")

    print("Your Score :", user_score)
    print("Robot Score:", robot_score)

    if user_score > robot_score:
        print("🏆 Congratulations! You Won The Game!")
    elif robot_score > user_score:
        print("🤖 Robot Won The Game!")
        print("😔Better Luck Next Time")
    else:
        print("🤝 Match Draw!")

    # Save High Score
    if user_score > high_score:
        high_score = user_score
        with open("highscore.txt", "w") as file:
            file.write(str(high_score))
        print("🎉 New High Score Saved!")

    print("Highest Score:", high_score)

    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("\n👋 Thanks for Playing!")
        break