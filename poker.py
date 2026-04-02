import random

# Step 1: Create deck
suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

deck = [(rank, suit) for suit in suits for rank in ranks]

# Step 2: Shuffle
random.shuffle(deck)

# Step 3: Deal cards
player = [deck.pop(), deck.pop()]
computer = [deck.pop(), deck.pop()]

print("Player:", player)
print("Computer:", computer)