# 🛡️ ShiftMe (Caesar Cipher)

A classic cryptography tool that allows you to encrypt and decrypt secret messages using the Caesar Cipher technique.

## ✨ Key Features
* **Dual Functionality:** Supports both **encoding** (hiding messages) and **decoding** (revealing messages).
* **Shift Customization:** Choose any number as a "shift" key to move letters down the alphabet.
* **Smart Handling:** Designed to maintain symbols, numbers, and spaces while only shifting the alphabetical characters.
* **Continuous Loop:** Allows you to keep encrypting or decrypting without restarting the program.

## 🛠️ How it Works
1. The script takes your text and a shift number.
2. It repositions each letter in the alphabet by the specified amount.
3. For decryption, it simply reverses the shift to bring back the original text.

## 🚀 How to Run

1. Open your terminal or command prompt.
2. Navigate to the `ShiftMe` directory.
3. Run the following command:

```bash
python ShiftMe.py
```