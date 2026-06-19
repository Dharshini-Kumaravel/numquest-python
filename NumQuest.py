import random
play_again = "y"
while play_again.lower() == "y":
  count=0
  secret_code = random.randint(1, 100)
  while True:
    count+=1
    answer = int(input("Guess the secret code (between 1 and 100): "))
    if answer == secret_code:
        print("Congratulations! You've guessed the secret code!")
        print(f"You guessed the secret code in {count} attempts.")
        play_again = input("Do You want to play again? (y/n): ").lower()
        break
    elif answer < secret_code:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
        
if play_again == "n":
    print("Thanks for playing! Goodbye!")


