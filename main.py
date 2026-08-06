# Python number guessing game
import random

lowest_num = 1
highest_num = 100
answer = random.randint(lowest_num, highest_num)
guesses = 0
is_running = True

print("Python Number Guessing Game")
print(f"Select a number between {lowest_num} and {highest_num} bro!")

# if the game is over, play again
def restart_game(is_running, guesses):
    while is_running:
        reply = input("Want to play again? ")
        if reply.lower() == "y":    
            return is_running == True
        elif reply.lower() == "n":
            return is_running ==  False
        else:
            return ("Return either 'y' or 'n' bro!!")

# game is running
while is_running:

    guess = input("Enter your guess: ")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < lowest_num or guess > highest_num:
            print("That number is out of range")
            print(f"Please select a number between {lowest_num} and {highest_num}.")
        elif guess < answer:
            print("Too low man! Try again!")
        elif guess > answer:
            print("Too high bro! Try again!")
        else:
            print(f"CORRECT! The answer was {answer}")
            print(f"Number of guesses: {guesses}")
            reply = restart_game(is_running, guesses)
            if reply == False:
                break
            else:
                guesses = 0
                answer = random.randint(lowest_num, highest_num)
                print("Python Number Guessing Game")
                print(f"Select a number between {lowest_num} and {highest_num}!")
                is_running = True

    else:
        print("Invalid guess")
        print(f"Please select a number between {lowest_num} and {highest_num}")