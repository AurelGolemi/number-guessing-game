# Number Guessing Game
 
A simple command-line number guessing game written in Python. The computer picks a secret number, and you try to guess it in as few attempts as possible. After every guess you get a hint telling you whether to go higher or lower.
 
---
 
## Table of Contents
 
- [Features](#features)
- [How to Play](#how-to-play)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Example Gameplay](#example-gameplay)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Customization](#customization)
- [Ideas for Improvement](#ideas-for-improvement)
- [License](#license)
 
---
 
## Features
 
- Random secret number generated on every game
- "Too high" and "too low" hints after each guess
- Attempt counter so you can try to beat your best score
- Input validation: non-numeric and out-of-range input is handled without crashing
- Option to play again without restarting the program
- No external dependencies, only the Python standard library
 
---
 
## How to Play
 
1. Start the game.
2. The computer picks a secret number in a set range (default: 1 to 100).
3. Type your guess and press Enter.
4. The game tells you if your guess is too high, too low, or correct.
5. Keep guessing until you find the number.
6. When you win, the game shows how many attempts you used and asks if you want to play again.
 
---
 
## Requirements
 
- Python 3.8 or later
 
Check your version with:
 
```bash
python --version
```
 
---
 
## Installation
 
```bash
# Clone the repository
git clone https://github.com/<your-username>/<your-repo-name>.git
 
# Move into the project folder
cd <your-repo-name>
```
 
No packages need to be installed.
 
---
 
## Usage
 
Run the game from your terminal:
 
```bash
python main.py
```
 
On some systems you may need to use `python3` instead:
 
```bash
python3 main.py
```
 
---
 
## Example Gameplay
 
```
Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
 
Enter your guess: 50
Too high! Try again.
 
Enter your guess: 25
Too low! Try again.
 
Enter your guess: 37
Too low! Try again.
 
Enter your guess: 42
Correct! You guessed the number in 4 attempts.
 
Play again? (y/n): n
Thanks for playing!
```
 
---
 
## How It Works
 
- The `random` module picks the secret number with `random.randint()`.
- A loop keeps asking for guesses until the player finds the number.
- Each guess is compared with the secret number to produce a hint.
- A `try/except` block catches invalid input, such as letters or empty entries, so the game keeps running.
- A counter tracks the number of attempts and displays it on a win.
- When the round ends, the player can choose to start a new game or quit.
 
---
 
## Project Structure
 
```
number-guessing-game/
├── main.py       # Game logic and entry point
└── README.md     # Project documentation
```
 
---
 
## Customization
 
You can change the difficulty by editing the values at the top of `main.py`:
 
```python
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 10   # Set to None for unlimited attempts
```
 
- A larger range makes the game harder.
- A lower attempt limit makes the game harder.
 
---
 
## Ideas for Improvement
 
- [ ] Difficulty levels (easy, medium, hard) with different ranges and attempt limits
- [ ] Save and display the best score
- [ ] Track statistics across rounds (games played, wins, average attempts)
- [ ] Two-player mode, where one player sets the number
- [ ] A graphical interface using Tkinter or Pygame
- [ ] Unit tests for the game logic
 
---
 
## License
 
This project is open source. Add your preferred license here (for example MIT).
 
---
 
Built by [Aurel Golemi](https://github.com/AurelGolemi).
 