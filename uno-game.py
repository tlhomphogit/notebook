import random

def create_deck():
    color_suites = ['Red', 'Yellow', 'Green', 'Blue']
    value_suites = [str(num) for num in range(0, 10)] + ['Skip', 'Reverse', 'Draw Two']
    wild_suites = ['Wild', 'Wild Draw Four']
    deck = []

    # Add colored cards
    for color in color_suites:
        # One 0 card per color
        deck.append(f"{color} 0")

        # Two of each 1-9 and action cards per color
        for value in value_suites[1:]:
            deck.append(f"{color} {value}")
            deck.append(f"{color} {value}")
        
    # Add wild cards
    for wild in wild_suites:
        for _ in range(4):
            deck.append(wild)

    random.shuffle(deck)
    return deck

create_deck()
            