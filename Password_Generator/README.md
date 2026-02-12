# 🔐 Password Generator

A security tool that creates strong, randomized passwords based on your specific requirements for length and complexity.

## ✨ Key Features
* **Customizable Complexity:** Choose exactly how many letters, numbers, and symbols you want in your password.
* **True Randomization:** Uses the `random` module to pick characters and shuffle them, ensuring the final result isn't predictable.
* **Security Focused:** Generates unique passwords that are much harder to crack than simple words or phrases.

## 🛠️ How it Works
1. The script asks for the desired count of letters, symbols, and numbers.
2. It gathers random characters from predefined sets.
3. **The Shuffle:** It shuffles the entire list of characters before joining them into a string, ensuring the password structure is completely hidden.

## 🚀 How to Run

1. Open your terminal or command prompt.
2. Navigate to the `Password_Generator` directory.
3. Run the following command:

```bash
python password_gen.py
```