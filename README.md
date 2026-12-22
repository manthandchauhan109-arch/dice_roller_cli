# Dice Roller CLI

A simple Python command-line dice roller that displays an ASCII-art 6-sided die and lets you roll again interactively.

## Features

- Rolls a random number from `1` to `6` using Python's built-in `random` module.
- Renders clean ASCII-art dice faces stored in a `DICE_FACES` lookup dictionary.
- Case-insensitive replay prompt (`y` / `Y` to roll again).
- No external dependencies required.

## Project Structure

```text
dice_roller_cli/
├── dice_roller.py   # ASCII dice faces, roll_die(), and CLI loop
├── .gitignore       # Git ignore rules
└── README.md        # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/dice_roller_cli.git
   cd dice_roller_cli
   ```

2. Run the script:
   ```bash
   python dice_roller.py
   ```

### Example Output

```text
[------]
[0    0]
[   0  ]
[0    0]
[------]
Press y to roll again and n to exit: n
```

## Improvements Applied

- Replaced six repeated `if no == ...:` blocks with a `DICE_FACES` dictionary lookup.
- Added `.strip().lower()` handling on the replay prompt and wrapped execution in `main()` with an `if __name__ == "__main__":` guard.
