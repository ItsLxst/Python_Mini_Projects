import pandas as pd

df = pd.read_csv("nato_phonetic_alphabet.csv")
alphabet = {row.letter: row.code for (index, row) in df.iterrows()}

while True:
    try:
        user = input("Enter the word you want to spell: ").upper()
        result = [alphabet[letter] for letter in user]
    except KeyError as e:
        print("Sorry only letters in the alphabet please.")
        continue
    else:
        print(result)
        break