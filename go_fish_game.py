#!/usr/bin/env python3
"""Go Fish — ask your opponent for a rank, collect sets of four.

Rules: you and the computer get 7 cards. Ask for a rank you hold;
if the opponent has it, they hand it over and you go again.
Otherwise "Go Fish" — draw a card. A completed set of four scores
a point. Most sets when the deck runs out wins.
"""
import random
from collections import Counter

RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]


def build_deck():
    deck = [(r, s) for s in SUITS for r in RANKS]
    random.shuffle(deck)
    return deck


def check_books(hand, books):
    """Remove completed sets of four from a hand, return points gained."""
    counts = Counter(r for r, _ in hand)
    gained = 0
    for rank, n in counts.items():
        if n == 4:
            hand[:] = [c for c in hand if c[0] != rank]
            books.append(rank)
            gained += 1
            print(f"  📚 Book completed: four {rank}s!")
    return gained


def show_hand(hand):
    return ", ".join(sorted(r for r, _ in hand))


def main():
    print("=== Go Fish ===")
    print("Ask for a rank you hold. Complete sets of four to score books.")
    print("Most books wins. Enter 'q' to quit.\n")
    deck = build_deck()
    player = [deck.pop() for _ in range(7)]
    computer = [deck.pop() for _ in range(7)]
    player_books, computer_books = [], []
    check_books(player, player_books)
    check_books(computer, computer_books)
    turn = "player"
    while True:
        print(f"\nYour hand ({len(player)}): {show_hand(player)}")
        print(f"Your books: {player_books or 'none'}  |  Computer books: {computer_books or 'none'}")
        print(f"Computer has {len(computer)} cards. Deck: {len(deck)}")
        if not deck and (not player or not computer):
            break
        if turn == "player":
            if not player:
                if deck:
                    player.append(deck.pop())
                else:
                    break
            try:
                rank = input("Ask for a rank (e.g. 7, K, A) or 'q': ").strip().upper()
            except (EOFError, KeyboardInterrupt):
                print("\nThanks for playing!")
                break
            if rank == "Q":
                print("Thanks for playing!")
                return
            if rank not in RANKS or rank not in [r for r, _ in player]:
                print("Ask for a rank you actually hold.")
                continue
            got = [c for c in computer if c[0] == rank]
            if got:
                computer = [c for c in computer if c[0] != rank]
                player.extend(got)
                print(f"Computer had {len(got)} {rank}(s) — you take them and go again!")
                check_books(player, player_books)
                if not computer and deck:
                    computer.append(deck.pop())
                continue  # go again
            print("Go Fish!")
            if deck:
                drawn = deck.pop()
                player.append(drawn)
                print(f"You drew a {drawn[0]}.")
                check_books(player, player_books)
                if drawn[0] == rank:
                    print("Lucky draw — you go again!")
                    continue
            turn = "computer"
        else:
            if not computer:
                if deck:
                    computer.append(deck.pop())
                else:
                    break
            rank = Counter(r for r, _ in computer).most_common(1)[0][0]
            print(f"Computer asks: do you have any {rank}s?")
            got = [c for c in player if c[0] == rank]
            if got:
                player = [c for c in player if c[0] != rank]
                computer.extend(got)
                print(f"  You hand over {len(got)} {rank}(s). Computer goes again.")
                check_books(computer, computer_books)
                if not player and deck:
                    player.append(deck.pop())
                continue
            print("  You say: Go Fish!")
            if deck:
                drawn = deck.pop()
                computer.append(drawn)
                check_books(computer, computer_books)
                if drawn[0] == rank:
                    print("  Computer drew what it asked for — it goes again.")
                    continue
            turn = "player"
    print("\n=== Game over ===")
    print(f"Your books ({len(player_books)}): {player_books}")
    print(f"Computer books ({len(computer_books)}): {computer_books}")
    if len(player_books) > len(computer_books):
        print("YOU WIN! 🎉")
    elif len(computer_books) > len(player_books):
        print("Computer wins.")
    else:
        print("It's a tie!")


if __name__ == "__main__":
    main()
