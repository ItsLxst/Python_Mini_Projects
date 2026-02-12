# ✉️ Mail Merge

A productivity tool that automates the process of generating personalized letters. It takes a template and a list of names to create individual, ready-to-send documents.

## ✨ Key Features
* **Automation:** Efficiently replaces placeholders (like `[name]`) in a template with actual names from a list.
* **File Handling:** Demonstrates advanced Python file I/O by reading from multiple directories and writing new files dynamically.
* **Batch Processing:** Can handle any number of names, generating a unique file for each person in seconds.

## 🛠️ How it Works
1. **Input:** The script reads a template letter from the `Input/Letter/` folder and a list of names from `Input/Names/`.
2. **Process:** It strips any extra whitespace from the names and replaces the target placeholder in the text.
3. **Output:** The personalized letters are saved in the `Output/ReadyToSend/` folder, titled specifically for each recipient.

> **Pro Tip:** Go ahead and change the content of `letter.txt` or add new names to `invited_names.txt`, then run the code to generate your own custom batch!

## 🚀 How to Run

1. Open your terminal or command prompt.
2. Navigate to the `Mail_Merge` directory.
3. Run the following command:

```bash
python main.py
```