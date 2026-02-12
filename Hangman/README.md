# 🪓 Hangman

A classic word-guessing game with a visual twist. Can you figure out the secret word before the man is fully hanged?

## 🎮 How to Play
1. The computer selects a random word from a predefined list.
2. You guess letters one by one.
3. **Lives:** For every wrong guess, you lose a life, and the visual hangman stage updates.
4. **Winning:** Guess all the letters in the word correctly before you run out of 6 lives!

## ✨ Key Features
* **Visual Stages:** Features ASCII art that evolves with every incorrect guess.
* **Dynamic Word List:** Pulls from an external library of words for high replayability.
* **Input Validation:** Handles repetitive guesses by letting the user know they've already tried a specific letter.

## 🚀 How to Run

1. Open your terminal or command prompt.
2. Navigate to the `Hangman` directory.
3. Run the following command:

```bash
python Hangman.py
```