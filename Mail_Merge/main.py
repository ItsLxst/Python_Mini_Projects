with open("./Input/Names/InvitedNames/invited_names.txt") as f:
    names = f.readlines()

with open("./Input/Letter/letter.txt") as f:
    content = f.read()

for name in names:
    stripped_name = name.strip()
    new_letter = content.replace('[name]', stripped_name)
    with open(f"./Output/ReadyToSend/letter_to_{stripped_name}.txt", "w") as f:
        f.write(new_letter)