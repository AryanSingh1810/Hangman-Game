# Hangman Game

A modern, beginner-friendly graphical **Hangman Game** built with Python and Tkinter as **Task 1** for the **CodeAlpha Virtual Python Programming Internship**.

---

## Project Description

Hangman is a classic word-guessing game where the player tries to uncover a hidden word one letter at a time. A secret word is randomly chosen from a predefined list of 5 words, and the player has a maximum of **6 incorrect attempts** before the game ends. Each wrong guess progressively draws a part of the Hangman figure on the screen.

---

## Internship Information

- **Organization:** CodeAlpha
- **Internship Domain:** Python Programming
- **Task:** Task 1 – Hangman Game
- **Author:** Aryan Singh

---

## Features

- Randomly selects 1 word from a predefined list of 5 words (`PYTHON`, `CODING`, `LAPTOP`, `PLANET`, `ROCKET`).
- Displays the hidden word with underscores (`_`) and reveals matching letters in their exact positions.
- Tracks and displays remaining attempts (starts at 6) and all incorrect guessed letters separately.
- Progressive 6-stage Hangman drawing using Tkinter `Canvas`:
  1. Base
  2. Vertical pole
  3. Top horizontal beam
  4. Rope
  5. Head
  6. Body, arms, and legs
- Input validation:
  - Accepts only a single alphabetic character (`A–Z`).
  - Case-insensitive (ignores uppercase/lowercase differences).
  - Prevents repeated guesses without deducting attempts.
- Clear win and loss result messages (revealing the secret word on loss).
- One-click **RESTART GAME** option and `Enter` key support for smooth gameplay.
- Modern dark navy blue GUI theme with white text and cyan/blue accents.

---

## Technologies Used

- **Python 3**
- **Tkinter** (Python's built-in GUI library)
- **Random** (Python's built-in module for random selection)

---

## Python Concepts Implemented

- Variables and data types (`str`, `int`, `bool`)
- Lists (`WORDS`, `correct_letters`, `wrong_letters`, `display_chars`)
- Strings and string methods (`.strip()`, `.upper()`, `.isalpha()`, `.join()`)
- `random` module (`random.choice()`)
- Functions and modular code organization
- Conditional statements (`if`, `elif`, `else`)
- Loops (`for` loops)
- User input and output via GUI widgets
- Event handling in Tkinter (button clicks, hover effects, and `<Return>` key binding)

---

## Installation Instructions

1. **Ensure Python 3 is installed** (Python 3.8 or higher recommended, with Tkinter included).
   ```bash
   python --version
   ```
2. **Clone or download the repository:**
   ```bash
   git clone <your-repository-url>
   cd Hangman_Game
   ```
3. *(Optional)* Verify dependencies (no external packages needed):
   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run the Game

Run the main script from inside the `Hangman_Game` directory:

```bash
python main.py
```

Or open the `Hangman_Game` folder in **VS Code**, open `main.py`, and click the **Run Python File** (`▶`) button.

---

## Game Rules

1. A hidden word is selected randomly at the start of each round.
2. Guess one letter at a time by typing it into the input box and clicking **GUESS** (or pressing `Enter`).
3. If your guessed letter is in the word, all matching positions are revealed.
4. If your guessed letter is not in the word, your remaining attempts decrease by `1`, and the next part of the Hangman is drawn.
5. Repeated guesses or invalid inputs (numbers, symbols, blanks, or multiple letters) are ignored without reducing your attempts.
6. Guess all letters before attempts reach `0` to **win**, or reach `6` incorrect guesses to trigger **Game Over**.
7. Click **RESTART GAME** at any time to start a new round.

---

## Screenshots

> *Placeholder: Add screenshots of the game UI (Start Screen, Mid-Game, Win Screen, and Game Over Screen) here before final GitHub submission.*

```text
[ Screenshot 1: Main Game Window ]
[ Screenshot 2: Winning State ]
[ Screenshot 3: Game Over State ]
```

---

## Author

**Aryan Singh**  
CodeAlpha Virtual Python Programming Internship
