import random as r



options = ["rock", "paper", "scissors"]



print("Welcome to Rock, Paper, Scissors!\n")
print("Type 'rock', 'paper', or 'scissors' to play. Type 'exit' to quit.")

computer = 0
user = 0



while True:
    user_choice = input("Your choice: ").lower()
    
    if user_choice == 'exit':
        print("Thanks for playing! Goodbye!")
        break
    elif user_choice not in options:
        print("Invalid choice. Please choose 'rock', 'paper', or 'scissors'.")
        continue
    
    computer_choice = r.choice(options)
    print(f"Computer chose: {computer_choice}")
    
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("You win!")
        user += 1
    else:
        print("Computer wins! Better luck next time!")
        computer += 1

    print(f"\nScore - You: {user}, Computer: {computer}\n")