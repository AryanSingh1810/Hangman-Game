"""
Hangman Game - CodeAlpha Python Programming Internship (Task 1)
Author: Aryan Singh

A graphical Hangman word-guessing game built using Python and Tkinter.
"""

import random
import tkinter as tk


# ---------------------------------------------------------------------------
# Constants and Color Palette (Dark Navy Theme with Cyan & Blue Accents)
# ---------------------------------------------------------------------------
WORDS = ["PYTHON", "CODING", "LAPTOP", "PLANET", "ROCKET"]
MAX_ATTEMPTS = 6

BG_NAVY = "#0A192F"       # Main window dark navy background
CARD_NAVY = "#112240"     # Card background
INNER_NAVY = "#172A45"    # Secondary inner box background
BORDER_BLUE = "#233554"   # Subtle card border color
TEXT_WHITE = "#F8FAFC"    # Primary white text
TEXT_MUTED = "#94A3B8"    # Secondary muted text
ACCENT_CYAN = "#22D3EE"   # Cyan highlight accent
ACCENT_BLUE = "#3B82F6"   # Blue button accent
BTN_CYAN = "#06B6D4"      # Guess button background
BTN_CYAN_HOVER = "#0891B2"
BTN_BLUE = "#2563EB"      # Restart button background
BTN_BLUE_HOVER = "#1D4ED8"
SUCCESS_GREEN = "#34D399" # Win / correct feedback color
ERROR_RED = "#F87171"     # Loss / incorrect feedback color
WARN_AMBER = "#FBBF24"    # Warning / repeated guess color


# ---------------------------------------------------------------------------
# Game State Variables
# ---------------------------------------------------------------------------
secret_word = ""
correct_letters = []
wrong_letters = []
remaining_attempts = MAX_ATTEMPTS
game_over = False

# Tkinter widget references (initialized in build_ui)
root = None
canvas = None
word_label = None
attempts_label = None
wrong_letters_label = None
status_label = None
result_label = None
letter_entry = None
guess_button = None


# ---------------------------------------------------------------------------
# Core Game Logic Functions
# ---------------------------------------------------------------------------
def choose_random_word():
    """Select and return one random word from the predefined 5-word list."""
    return random.choice(WORDS)


def get_masked_word(word, guessed):
    """Build the hidden word display using underscores for unguessed letters."""
    display_chars = []
    for char in word:
        if char in guessed:
            display_chars.append(char)
        else:
            display_chars.append("_")
    return "  ".join(display_chars)


def is_word_guessed(word, guessed):
    """Return True if every letter in the secret word has been guessed."""
    for char in word:
        if char not in guessed:
            return False
    return True


def evaluate_guess(raw_input):
    """
    Validate and process a player's letter guess.

    Returns a tuple: (status_message, status_color)
    """
    global remaining_attempts, game_over

    if game_over:
        return ("Game is already over. Click RESTART GAME to play again.", WARN_AMBER)

    # Normalize input: remove whitespace and ignore letter case
    guess = raw_input.strip().upper()

    # Validate that input is a single English alphabetic character
    if len(guess) != 1 or not guess.isalpha() or not guess.isascii():
        return ("Invalid input! Please enter a single letter (A-Z).", WARN_AMBER)

    # Prevent repeated guesses without reducing attempts
    if guess in correct_letters or guess in wrong_letters:
        return (f"You already guessed '{guess}'. Try a different letter!", WARN_AMBER)

    # Check if the guessed letter is in the secret word
    if guess in secret_word:
        correct_letters.append(guess)
        if is_word_guessed(secret_word, correct_letters):
            game_over = True
            return ("You found all the letters!", SUCCESS_GREEN)
        return (f"Good job! '{guess}' is in the word.", SUCCESS_GREEN)
    else:
        wrong_letters.append(guess)
        remaining_attempts -= 1
        if remaining_attempts <= 0:
            remaining_attempts = 0
            game_over = True
            return ("No attempts remaining!", ERROR_RED)
        return (f"Oops! '{guess}' is not in the word.", ERROR_RED)


def reset_game_state():
    """Reset all game variables for a fresh round."""
    global secret_word, correct_letters, wrong_letters, remaining_attempts, game_over
    secret_word = choose_random_word()
    correct_letters = []
    wrong_letters = []
    remaining_attempts = MAX_ATTEMPTS
    game_over = False


# ---------------------------------------------------------------------------
# Canvas Drawing Helpers
# ---------------------------------------------------------------------------
def draw_rounded_rect(target_canvas, x1, y1, x2, y2, radius=16, **kwargs):
    """Draw a rounded-corner rectangle on a Tkinter Canvas."""
    points = [
        x1 + radius, y1,
        x2 - radius, y1,
        x2, y1,
        x2, y1 + radius,
        x2, y2 - radius,
        x2, y2,
        x2 - radius, y2,
        x1 + radius, y2,
        x1, y2,
        x1, y2 - radius,
        x1, y1 + radius,
        x1, y1,
    ]
    return target_canvas.create_polygon(points, smooth=True, **kwargs)


def draw_hangman(mistakes):
    """
    Draw the Hangman figure progressively based on the number of mistakes (0-6).

    1st mistake: Base
    2nd mistake: Vertical pole
    3rd mistake: Top horizontal beam
    4th mistake: Rope
    5th mistake: Head
    6th mistake: Body, arms, and legs
    """
    if canvas is None:
        return

    canvas.delete("all")

    # Draw rounded card background inside the canvas
    draw_rounded_rect(
        canvas, 6, 6, 334, 184, radius=18,
        fill=INNER_NAVY, outline=BORDER_BLUE, width=2
    )

    gallows_color = ACCENT_CYAN
    figure_color = TEXT_WHITE if mistakes < MAX_ATTEMPTS else ERROR_RED

    # 1st mistake: Base
    if mistakes >= 1:
        canvas.create_line(60, 166, 190, 166, width=4, fill=gallows_color, capstyle=tk.ROUND)

    # 2nd mistake: Vertical pole
    if mistakes >= 2:
        canvas.create_line(105, 166, 105, 24, width=4, fill=gallows_color, capstyle=tk.ROUND)

    # 3rd mistake: Top horizontal beam
    if mistakes >= 3:
        canvas.create_line(105, 24, 220, 24, width=4, fill=gallows_color, capstyle=tk.ROUND)

    # 4th mistake: Rope
    if mistakes >= 4:
        canvas.create_line(220, 24, 220, 48, width=3, fill=WARN_AMBER, capstyle=tk.ROUND)

    # 5th mistake: Head
    if mistakes >= 5:
        canvas.create_oval(202, 48, 238, 84, width=3, outline=figure_color)

    # 6th mistake: Body, arms, and legs
    if mistakes >= 6:
        # Body
        canvas.create_line(220, 84, 220, 128, width=3, fill=figure_color, capstyle=tk.ROUND)
        # Left arm and right arm
        canvas.create_line(220, 96, 196, 114, width=3, fill=figure_color, capstyle=tk.ROUND)
        canvas.create_line(220, 96, 244, 114, width=3, fill=figure_color, capstyle=tk.ROUND)
        # Left leg and right leg
        canvas.create_line(220, 128, 198, 156, width=3, fill=figure_color, capstyle=tk.ROUND)
        canvas.create_line(220, 128, 242, 156, width=3, fill=figure_color, capstyle=tk.ROUND)


# ---------------------------------------------------------------------------
# UI Update & Event Handling Functions
# ---------------------------------------------------------------------------
def update_display(status_msg=None, status_color=TEXT_MUTED):
    """Refresh all GUI labels, canvas drawing, and control states."""
    mistakes = MAX_ATTEMPTS - remaining_attempts

    # Update Hangman drawing
    draw_hangman(mistakes)

    # Update hidden word display
    word_label.config(text=get_masked_word(secret_word, correct_letters))

    # Update remaining attempts with color feedback
    attempts_color = ACCENT_CYAN
    if remaining_attempts <= 2:
        attempts_color = ERROR_RED
    elif remaining_attempts <= 4:
        attempts_color = WARN_AMBER
    attempts_label.config(text=f"{remaining_attempts} / {MAX_ATTEMPTS}", fg=attempts_color)

    # Update incorrect letters list
    if wrong_letters:
        wrong_letters_label.config(text=", ".join(wrong_letters), fg=ERROR_RED)
    else:
        wrong_letters_label.config(text="None", fg=TEXT_MUTED)

    # Update game status message
    if status_msg is not None:
        status_label.config(text=status_msg, fg=status_color)

    # Update result area and input controls on win or loss
    if game_over:
        letter_entry.config(state="disabled")
        guess_button.config(state="disabled")
        if is_word_guessed(secret_word, correct_letters):
            result_label.config(
                text=f"Congratulations! You won! The word is '{secret_word}'.",
                fg=SUCCESS_GREEN,
            )
        else:
            result_label.config(
                text=f"Game Over! You ran out of attempts. The word was '{secret_word}'.",
                fg=ERROR_RED,
            )
    else:
        letter_entry.config(state="normal")
        guess_button.config(state="normal")
        result_label.config(text="", fg=TEXT_WHITE)


def handle_guess(event=None):
    """Handle the GUESS button click or Enter key press."""
    if game_over:
        return

    user_input = letter_entry.get()
    letter_entry.delete(0, tk.END)

    status_msg, status_color = evaluate_guess(user_input)
    update_display(status_msg, status_color)

    if not game_over:
        letter_entry.focus_set()


def start_new_game():
    """Start or restart the Hangman game and reset the UI."""
    reset_game_state()
    letter_entry.config(state="normal")
    letter_entry.delete(0, tk.END)
    update_display("Game started! Enter a letter and click GUESS.", ACCENT_CYAN)
    letter_entry.focus_set()


def bind_button_hover(button, normal_bg, hover_bg):
    """Add smooth hover color transitions to a Tkinter button."""
    def on_enter(_event):
        if button["state"] == "normal":
            button.config(bg=hover_bg)

    def on_leave(_event):
        button.config(bg=normal_bg)

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)


# ---------------------------------------------------------------------------
# GUI Layout Construction
# ---------------------------------------------------------------------------
def build_ui():
    """Create and configure all Tkinter widgets for the Hangman Game."""
    global root, canvas, word_label, attempts_label
    global wrong_letters_label, status_label, result_label
    global letter_entry, guess_button

    root = tk.Tk()
    root.title("Hangman Game - CodeAlpha Internship")
    root.geometry("620x700")
    root.minsize(580, 680)
    root.configure(bg=BG_NAVY)

    # Main centered container
    container = tk.Frame(root, bg=BG_NAVY)
    container.pack(fill="both", expand=True, padx=26, pady=14)

    # ---------------- Header Section ----------------
    header_frame = tk.Frame(container, bg=BG_NAVY)
    header_frame.pack(fill="x", pady=(0, 10))

    title_label = tk.Label(
        header_frame,
        text="HANGMAN GAME",
        font=("Segoe UI", 22, "bold"),
        bg=BG_NAVY,
        fg=ACCENT_CYAN,
    )
    title_label.pack()

    subtitle_label = tk.Label(
        header_frame,
        text="Guess the hidden word before you run out of attempts.",
        font=("Segoe UI", 10),
        bg=BG_NAVY,
        fg=TEXT_MUTED,
    )
    subtitle_label.pack(pady=(3, 0))

    # ---------------- Game Area Card ----------------
    game_card = tk.Frame(
        container,
        bg=CARD_NAVY,
        highlightbackground=BORDER_BLUE,
        highlightthickness=2,
        padx=18,
        pady=12,
    )
    game_card.pack(fill="x", pady=(0, 10))

    # Hangman Drawing Canvas (centered)
    canvas = tk.Canvas(
        game_card,
        width=340,
        height=190,
        bg=CARD_NAVY,
        highlightthickness=0,
    )
    canvas.pack(pady=(0, 10))

    # Hidden Word Card
    word_card = tk.Frame(
        game_card,
        bg=INNER_NAVY,
        highlightbackground=BORDER_BLUE,
        highlightthickness=1,
        padx=12,
        pady=8,
    )
    word_card.pack(fill="x", pady=(0, 10))

    word_label = tk.Label(
        word_card,
        text="",
        font=("Consolas", 24, "bold"),
        bg=INNER_NAVY,
        fg=TEXT_WHITE,
    )
    word_label.pack()

    # Stats Row (Remaining Attempts & Incorrect Letters)
    stats_frame = tk.Frame(game_card, bg=CARD_NAVY)
    stats_frame.pack(fill="x", pady=(0, 8))
    stats_frame.columnconfigure(0, weight=1)
    stats_frame.columnconfigure(1, weight=1)

    attempts_card = tk.Frame(
        stats_frame,
        bg=INNER_NAVY,
        highlightbackground=BORDER_BLUE,
        highlightthickness=1,
        padx=12,
        pady=10,
    )
    attempts_card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

    tk.Label(
        attempts_card,
        text="REMAINING ATTEMPTS",
        font=("Segoe UI", 9, "bold"),
        bg=INNER_NAVY,
        fg=TEXT_MUTED,
    ).pack()

    attempts_label = tk.Label(
        attempts_card,
        text="6 / 6",
        font=("Segoe UI", 16, "bold"),
        bg=INNER_NAVY,
        fg=ACCENT_CYAN,
    )
    attempts_label.pack(pady=(4, 0))

    wrong_card = tk.Frame(
        stats_frame,
        bg=INNER_NAVY,
        highlightbackground=BORDER_BLUE,
        highlightthickness=1,
        padx=12,
        pady=10,
    )
    wrong_card.grid(row=0, column=1, sticky="nsew", padx=(6, 0))

    tk.Label(
        wrong_card,
        text="INCORRECT LETTERS",
        font=("Segoe UI", 9, "bold"),
        bg=INNER_NAVY,
        fg=TEXT_MUTED,
    ).pack()

    wrong_letters_label = tk.Label(
        wrong_card,
        text="None",
        font=("Segoe UI", 13, "bold"),
        bg=INNER_NAVY,
        fg=TEXT_MUTED,
        wraplength=210,
    )
    wrong_letters_label.pack(pady=(6, 0))

    # Game Status Label
    status_label = tk.Label(
        game_card,
        text="",
        font=("Segoe UI", 10, "bold"),
        bg=CARD_NAVY,
        fg=ACCENT_CYAN,
    )
    status_label.pack(pady=(4, 0))

    # ---------------- Input Area Card ----------------
    input_card = tk.Frame(
        container,
        bg=CARD_NAVY,
        highlightbackground=BORDER_BLUE,
        highlightthickness=2,
        padx=20,
        pady=14,
    )
    input_card.pack(fill="x", pady=(0, 12))

    input_row = tk.Frame(input_card, bg=CARD_NAVY)
    input_row.pack()

    tk.Label(
        input_row,
        text="Enter a letter:",
        font=("Segoe UI", 11, "bold"),
        bg=CARD_NAVY,
        fg=TEXT_WHITE,
    ).pack(side="left", padx=(0, 10))

    letter_entry = tk.Entry(
        input_row,
        width=4,
        font=("Segoe UI", 16, "bold"),
        justify="center",
        bg=INNER_NAVY,
        fg=TEXT_WHITE,
        insertbackground=ACCENT_CYAN,
        relief="flat",
        highlightthickness=2,
        highlightbackground=ACCENT_BLUE,
        highlightcolor=ACCENT_CYAN,
    )
    letter_entry.pack(side="left", padx=(0, 12), ipady=4)
    letter_entry.bind("<Return>", handle_guess)

    guess_button = tk.Button(
        input_row,
        text="GUESS",
        command=handle_guess,
        font=("Segoe UI", 11, "bold"),
        bg=BTN_CYAN,
        fg=BG_NAVY,
        activebackground=BTN_CYAN_HOVER,
        activeforeground=BG_NAVY,
        relief="flat",
        cursor="hand2",
        padx=18,
        pady=7,
    )
    guess_button.pack(side="left", padx=(0, 10))
    bind_button_hover(guess_button, BTN_CYAN, BTN_CYAN_HOVER)

    restart_button = tk.Button(
        input_row,
        text="RESTART GAME",
        command=start_new_game,
        font=("Segoe UI", 11, "bold"),
        bg=BTN_BLUE,
        fg=TEXT_WHITE,
        activebackground=BTN_BLUE_HOVER,
        activeforeground=TEXT_WHITE,
        relief="flat",
        cursor="hand2",
        padx=16,
        pady=7,
    )
    restart_button.pack(side="left")
    bind_button_hover(restart_button, BTN_BLUE, BTN_BLUE_HOVER)

    # ---------------- Result Area ----------------
    result_card = tk.Frame(
        container,
        bg=CARD_NAVY,
        highlightbackground=BORDER_BLUE,
        highlightthickness=1,
        padx=16,
        pady=12,
    )
    result_card.pack(fill="x")

    result_label = tk.Label(
        result_card,
        text="",
        font=("Segoe UI", 12, "bold"),
        bg=CARD_NAVY,
        fg=TEXT_WHITE,
        wraplength=520,
    )
    result_label.pack()


def main():
    """Initialize the UI, start the first game, and run the Tkinter event loop."""
    build_ui()
    start_new_game()
    root.mainloop()


if __name__ == "__main__":
    main()
