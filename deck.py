"""
Course Number: ENGR 13300
Semester: Fall 2025

Description:
    This program implements a GUI-based Blackjack game using Tkinter.
    Players can place bets, hit, stand, and play against a dealer
    following standard blackjack rules.

Assignment Information:
    Assignment:     ind proj 
    Team ID:        LC5, Team 22
    Author:         Marcus Douge, douge@purdue.edu
    Date:           12/09/2025

Contributors:
    Name, login@purdue [repeat for each]

    My contributor(s) helped me:
    [ ] understand the assignment expectations without
        telling me how they will approach it.
    [ ] understand different ways to think about a solution
        without helping me plan my solution.
    [ ] think through the meaning of a specific error or
        bug present in my code without looking at my code.
    Note that if you helped somebody else with their code, you
    have to list that person as a contributor here as well.

Academic Integrity Statement:
    I have not used source code obtained from any unauthorized
    source, either modified or unmodified; nor have I provided
    another student access to my code.  The project I am
    submitting is my own original work.
"""

from card import Card
import random

class Deck:
    """standard 52-card deck"""
    
    def __init__(self):
        """initialize and shuffle deck of cards"""
        suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 
                 'Jack', 'Queen', 'King', 'Ace']
        
        self.cards = []
        for s in suits:
            for r in ranks:
                self.cards.append(Card(s, r))
        
        random.shuffle(self.cards)
    
    def deal(self):
        """
        deal one card from the deck
        out:
            Card: dealt card, None if empty deck
        """
        if len(self.cards) > 0:
            return self.cards.pop()
        return None
    
    def cards_remaining(self):
        """
        number of cards remaining in the deck
        out:
            int: Number of cards left
        """
        return len(self.cards)
