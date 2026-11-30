# Python Projects 🐍

This folder contains three beginner-friendly Python projects.

## 1. Hangman Game

A word-guessing game. The program selects a random word, and the player guesses one letter at a time.

**Features**
- Random word selection
- Six incorrect guesses allowed
- Input validation
- Prevents repeated guesses
- Win and lose messages

**Run**
```bash
python3 Hangman.py
```

## 2. Stock Portfolio Tracker

A command-line program that lets users select stocks, enter quantities, calculate investment values, and optionally save a CSV summary.

**Features**
- Stock selection from a predefined dictionary
- Quantity validation
- Individual and total investment calculations
- Optional CSV export to `portfolio_summary.csv`

**Important:** Stock prices are hardcoded sample values, not live market prices.

**Run**
```bash
python3 Stock.py
```

## 3. JPG File Organizer Automation

A file-organization script that moves `.jpg` images from a `source_images` folder into a `jpg_images` folder.

**Features**
- Creates the destination folder automatically
- Detects `.jpg` files, including uppercase `.JPG`
- Skips files when the same filename already exists in the destination
- Reports how many files were moved

**Folder setup**
Place `Automation.py` beside a folder named `source_images`:

```text
Python_Projects/
├── Automation.py
└── source_images/
    ├── photo1.jpg
    └── photo2.jpg
```

**Run**
```bash
python3 Automation.py
```

**Important:** This program moves the original image files. Test with copies of images first.

## Technologies Used

- Python
- `random`
- `csv`
- `os`
- `shutil`

## About

These projects were created as part of a Python programming learning journey.
