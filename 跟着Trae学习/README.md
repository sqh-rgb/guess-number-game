# Guess Number Game

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A simple yet well-structured command-line number guessing game with dual difficulty modes, built in Python.

---

## Overview

`guess-number-game` is an interactive CLI game where the computer randomly picks a number within a specified range, and the player tries to guess it. After each attempt, the game provides real-time feedback — indicating whether the guess is too high, too low, or correct — and tracks the total number of attempts.

---

## Features

- Two difficulty levels:
  - **Easy Mode** — Guess a number between **1 and 100**
  - **Hard Mode** — Guess a number between **1 and 200**
- Instant feedback on every guess ("Too high" / "Too low")
- Guess counter displayed upon successful completion
- Robust input validation (non-integer and out-of-range inputs are gracefully handled)
- Clean, single-file implementation with zero external dependencies

---

## Quick Start

### Prerequisites

- Python 3.6 or higher

### Run the Game

```bash
git clone https://github.com/<your-username>/guess-number-game.git
cd guess-number-game
python guess-number-game.py
```

---

## Gameplay

```
Please select difficulty:
1 = Easy Mode (1 to 100)
2 = Hard Mode (1 to 200)
Enter your choice (1 or 2): 1

I'm thinking of a number between 1 and 100. Can you guess what it is?
Enter your guess: 50
Too high! Try again.
Enter your guess: 25
Too low! Try again.
Enter your guess: 37
Congratulations! The answer is 37.
You guessed it in 3 tries.
```

### Error Handling

| Input | Response |
|-------|----------|
| `abc` | "Please enter a valid integer!" |
| `999` (Easy) | "Please enter a number between 1 and 100!" |

---

## Project Structure

```
guess-number-game/
├── guess-number-game.py    # Main game script
├── README.md               # Project documentation
└── LICENSE                 # MIT License
```

---

## Code Overview

The game is structured as a single Python module:

- `guess_number_game()` — the main game loop
  - Prompts the user to select difficulty
  - Generates a random integer using `random.randint()`
  - Runs an interactive guessing loop with `while True`
  - Counts attempts and provides typed-input safety via `try/except ValueError`

```python
def guess_number_game():
    """Main game loop for the number guessing game."""
    # Difficulty selection
    # Random number generation
    # Guessing loop with feedback
    # Attempt counter and victory message
```

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.6+** | Core language |
| **`random`** (stdlib) | Secure pseudo-random number generation |

No third-party libraries required.

---

## Contributing

Contributions are welcome. To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add some feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
