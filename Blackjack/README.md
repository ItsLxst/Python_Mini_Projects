# 🃏 Blackjack

A fully functional, text-based Python implementation of the classic casino card game, Blackjack (also known as 21). Can you beat the dealer without going bust?

## 🎮 How to Play
The goal is simple: get a hand score as close to **21** as possible without going over. 

1. You start with two cards and play against the computer (the dealer).
2. Type `y` to draw another card (hit) or `n` to pass (stand).
3. **Smart Aces:** An Ace counts as 11, but if drawing a new card pushes your score over 21, the Ace automatically adjusts its value to 1 to save you from busting!
4. **Dealer Rules:** The dealer is forced to continue drawing cards until their score is at least 17.

## 🚀 How to Run

1. Open your terminal or command prompt.
2. Navigate to the `Blackjack` directory.
3. Run the following command:

```bash
python blackjack.py
```