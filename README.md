# 🎮 TASK 01: Hangman Game

---

## 🚀 Project Overview

This project presents a Python-based Hangman Game, an interactive word-guessing application designed to provide an engaging and enjoyable gaming experience while strengthening logical thinking and problem-solving skills. Developed using Python, the game challenges players to guess a hidden word by entering one letter at a time within a limited number of attempts. It demonstrates the practical application of core programming concepts through an intuitive command-line interface.
The project incorporates essential Python concepts such as loops, conditional statements, functions, string manipulation, lists, and randomization to create a dynamic and user-friendly gameplay experience. It emphasizes clean code structure, efficient logic, and interactive user engagement while showcasing the fundamentals of game development using Python.
This project highlights how programming can be combined with creativity to develop interactive applications, serving as a strong foundation for building more advanced games and software solutions. It also reflects the practical implementation of Python in designing engaging, logic-driven applications that enhance both learning and entertainment.

---

## ✨ Features

- 🎲 Randomly selects a word from a predefined list each round
- 🔤 Accepts letter guesses in any case (uppercase or lowercase)
- 🧩 Displays progress as blanks that fill in with correct guesses
- ❌ Tracks wrong guesses out of a maximum of 6
- 🛡️ Handles invalid input and repeated guesses without crashing
- 🏆 Clear win/loss messages, revealing the word either way

---

## 🔤 Word List

Five predefined words, chosen to keep the game approachable:

`elephant` · `guitar` · `mountain` · `sunshine` · `library`

---

## ⚙️ How It Works

1. A word is randomly selected from the list.
2. The word is displayed as underscores — one per letter.
3. The player guesses a letter.
4. If it's in the word, all matching positions are revealed.
5. If it's not, the wrong-guess count increases.
6. The game ends when the word is fully guessed (win) or 6 wrong guesses are made (loss).

**Example interaction:**
```
Welcome to Hangman!
The word has 6 letters. You have 6 wrong guesses allowed.

Word: _ _ _ _ _ _
Wrong guesses: 0/6

Guess a letter: g
Correct!

Word: g _ _ _ _ _
Wrong guesses: 0/6
Guessed letters: g

Guess a letter: x
Wrong! 5 guesses left.
```

---

## 🛠️ Technologies Used

| Tool / Concept | Purpose |
|---|---|
| **Python** | Core programming language |
| `random.choice()` | Selects the secret word |
| `while` loop | Keeps the game running until win or loss |
| `if / elif / else` | Handles correct, incorrect, and repeated guesses |
| Lists & string operations | Building and updating the word display |

---

## 📂 Project Structure

```
📦 Hangman-Game
 ┣ 📜 hangman.py     # Full game logic
 ┗ 📜 README.md      # Project documentation
```

---

## 🎯 Key Concepts Learned

- Structuring a game loop around a clear win/loss condition
- Writing input validation that fails gracefully instead of crashing
- Using list comprehensions to build dynamic output (the blanks display)
- Keeping a small project clean rather than over-engineered

---

## 🚀 Future Improvements

- [ ] Expand the word list with categories (animals, countries, food, etc.)
- [ ] Add a hint system for stuck players
- [ ] Track wins/losses across multiple rounds in one session
- [ ] Add a simple ASCII hangman figure that builds with each wrong guess
- [ ] Introduce difficulty levels based on word length

---
