
import random

li = ["rock", "paper", "scissor"]

while True:

    c_count = 0
    u_count = 0

    user_choice = int(input("""
Game Start.....
1 Yes
2 No | Exit
Enter choice: 
"""))

    if user_choice == 1:

        for i in range(1, 6):

            user_input = int(input("""
Enter a number between 1 to 3:
1 rock
2 paper
3 scissor
Enter choice: 
"""))

            if user_input == 1:
                u_choice = "rock"
            elif user_input == 2:
                u_choice = "paper"
            elif user_input == 3:
                u_choice = "scissor"
            else:
                print("Invalid input!")
                continue

            c_choice = random.choice(li)

            print("Computer choice:", c_choice)
            print("User choice:", u_choice)

            if c_choice == u_choice:
                print("Game Draw")

            elif (u_choice == "rock" and c_choice == "scissor") or \
                 (u_choice == "paper" and c_choice == "rock") or \
                 (u_choice == "scissor" and c_choice == "paper"):

                print("You win")
                u_count += 1

            else:
                print("Computer win")
                c_count += 1

        print("\nFinal Result")

        print("User count:", u_count)
        print("Computer count:", c_count)

        if u_count == c_count:
            print("Final result: Game Draw!")

        elif u_count > c_count:
            print("Final result: You win the Game!")

        else:
            print("Final result: Computer wins the Game!")

    else:
        print("Game Exit!")
        break
