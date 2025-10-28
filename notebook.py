def create_deck():
    colors = ["Red", "Green", "Blue", "Yellow"]
    values = [str(n) for n in range(0, 10)] + ["Skip", "Reverse", "Draw Two"]
    deck = [f"{c} {v}" for c in colors for v in values]
    random.shuffle(deck)
    return deck

def draw_card(deck):
    return deck.pop() if deck else None

def is_valid_move(card, top_card):
    return (card.split()[0] == top_card.split()[0]) or (card.split()[1] == top_card.split()[1])

def play_turn(player_hand, deck, top_card):
    print(f"Top card: {top_card}")
    print("Your hand:", player_hand)
    # (Simplified logic here)
    return new_top_card

def check_winner(players):
    for player, hand in players.items():
        if len(hand) == 0:
            return player
    return None

def main():
    deck = create_deck()
    players = {"Player 1": [], "Player 2": []}
    # setup & game loop
    # ...

if __name__ == "__main__":
    main()