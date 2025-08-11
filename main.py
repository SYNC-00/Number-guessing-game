import random
import os
import time

SCORE_FILE = "ur_scores.txt"
print("\nWELCOME TO THE NUMBER GUESSING GAME...")

player1 = input("Enter player 1 name: ")
player2 = input("Enter player 2 name: ")
player_scores = {player1: 0, player2: 0}

if os.path.exists(SCORE_FILE):
    file = open(SCORE_FILE, mode="r")
    lines = file.readlines()
    for line in lines:
        parts = line.strip().split(" score is: ")
        if len(parts) == 2:
            name, score_str = parts
            if name in player_scores:
                player_scores[name] = int(score_str)
    file.close()

else:
    score = 0   #if file isnt created then start at 0


print(f"Hi, Welcome!!! {player1}'s current score is: {player_scores[player1]}, {player2}'s current score is {player_scores[player2]}")
    

while True:

    print("\n1. Easy\n2. Medium\n3. Hard")
    choice = input("Select difficulty: ")
    

    if choice == "1":
        vi = "- The numbers uh could guess for EASY, range from 1-10\n- You get 8 chances\n- base_points = 10"
        print(vi)

    elif choice == "2":
        io = "- The numbers uh could guess for MEDIUM, range from 1-50\n- You get 6 chances\n- base_points - 25"
        print(io)

    elif choice == "3":
        oi = "- The numbers uh could guess for HARD, range from 1-100\n- You get 4 chances\n- base_points - 50"
        print(oi)

    else:
        print("Invalid option selected! Please select from 1, 2, or 3 ")
        continue
     

    if choice == "1":
        secret_number = random.randint(1, 10)
        tries = total_tries = 8
        base_points = 10
    elif choice == "2":
        secret_number = random.randint(1,50)
        tries = total_tries = 6
        base_points = 25
    elif choice == "3":
        secret_number = random.randint(1, 100)
        tries = total_tries = 4
        base_points = 50

    guessed_correctly = False
    current_player = player1

    while tries > 0:
        print(f"\n{current_player}'s turn!")
        start_time = time.time()


        try:
            guess = int(input(f"Guess the number(You have {tries} tries left, 10s limit ): "))

        except ValueError:
            print("Please enter a valid no")
            continue

        elapsed_time = time.time() - start_time
        if elapsed_time > 10:
            print("⏳ Time’s up! You missed your turn.")
            tries -= 1
            current_player = player1 if current_player == player2 else player2
            continue

    

        if guess == secret_number:
            print(f"🎉 Correct! {current_player} wins this round!")
            points_awarded = tries * 2
            player_scores[current_player] += points_awarded
            print(f"🏆 {current_player} earned {points_awarded} points. Total score: {player_scores[current_player]}")
            guessed_correctly = True
            break
        

        elif guess < secret_number:
            print("Too Low")

        else:
            print("Too High")



        if tries == total_tries // 2:
            if secret_number % 2 == 0:
                print("💡 Hint: The number is even.")
            else:
                print("💡 Hint: The number is odd.")
        


        tries -= 1
        current_player = player1 if current_player == player2 else player2



    file1 = open(SCORE_FILE, mode="w")
    for player, sc in player_scores.items():
        file1.write(f"{player}'s score is: {sc}\n")
    file1.close()

    if not guessed_correctly:
        print(f"Out of tries, the nuumber was {secret_number}")
                       
                       


    play_again = input("Do uh want to play again(y/n): ").strip().lower()
    if play_again != "y":
        print("Thanks for playing!! Final score:", player_scores)
        break

       
