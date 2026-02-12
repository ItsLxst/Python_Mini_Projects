import data
import vs
import random
import clearconsole

def game(current_score, previous_winner = None):
    clearconsole.clear()
    if current_score > 0:
        print(f"You're right! Current score: {current_score}\n")
    if previous_winner:
        chosen1 = previous_winner
    else:
        chosen1 = random.choice(data.data)
    print("Welcome to Higher Lower!")
    print(f"Compare A: {chosen1['name']}, a {chosen1['description']}, from {chosen1['country']}.")

    print(vs.vs)
    chosen2 = random.choice(data.data)
    while chosen2 == chosen1:
        chosen2 = random.choice(data.data)
    print(f"Compare B: {chosen2['name']}, a {chosen2['description']}, from {chosen2['country']}.")

    A_B = input("Who has more followers? Type 'A' or 'B': ").upper()

    def more(chosen1,chosen2):
        if chosen1['follower_count'] > chosen2['follower_count']:
            return "A"
        else:
            return "B"
        
    winner = more(chosen1,chosen2)
    if winner == A_B:
        current_score += 1
        next_A = chosen1 if winner == "A" else chosen2
        game(current_score, previous_winner= next_A)
    else:
        print(f"Sorry, that's wrong! Final score: {current_score} ")

game(0)