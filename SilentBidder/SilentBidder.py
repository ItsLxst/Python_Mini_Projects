import os
print("Welcome to the SilentBidder!")

bids = {}

def add_bid(Name, Bid):
    bids[Name] = Bid


def clear():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

while True:
    Name = input("What is your name? ")
    Bid = float(input("What is your bid? "))
    add_bid(Name, Bid)

    other = input("Is there anyone else that wants to bid? yes/no: ").lower()
    if other == "no":
        break
    clear()

max_bidder = max(bids, key=bids.get)
print(f"The winner is {max_bidder} with a bid of ${bids[max_bidder]}")