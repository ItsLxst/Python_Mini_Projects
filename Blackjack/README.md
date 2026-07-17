# 🃏 Blackjack

A fully functional, text-based Python implementation of the classic casino card game, Blackjack (also known as 21). Can you beat the dealer without going bust?

---

## ✨ Features

* **Smart Aces:** An Ace counts as 11, but if drawing a new card pushes your score over 21, the Ace automatically adjusts its value to 1 to save you from busting!
* **Dealer Rules:** The dealer is forced to continue drawing cards until their score is at least 17.
* **Interactive Gameplay:** Quick and smooth terminal-based experience using simple inputs (`y`/`n`).

---

## 🛠️ Technologies

* **Python 3.x**

---

## 🎮 How to Play

The goal is simple: get a hand score as close to **21** as possible without going over. 

1. You start with two cards and play against the computer (the dealer).
2. Type `y` to draw another card (hit) or `n` to pass (stand).

---

## 🚀 Getting Started

Requirements:

- Python 3.x

1. **Navigate to the Blackjack folder:**
   ```bash
   cd Blackjack
   ```
2. **Run the Game:**
   ```bash
   python blackjack.py
   ```
   
---

## 📚 What I Learned

- **Functions & Code Organization:** Breaking down the game logic into reusable functions such as card dealing, score calculation, and result comparison.

- **Game Logic & Conditional Statements:** Implementing Blackjack rules including Blackjack detection, bust conditions, dealer behavior, and win/lose scenarios.

- **List Manipulation:** Managing player and dealer hands using Python lists and dynamically updating card values.

- **Randomization:** Using Python's `random` module to simulate card drawing mechanics.

- **User Input Handling:** Creating an interactive terminal-based game loop using user decisions to control gameplay flow.
