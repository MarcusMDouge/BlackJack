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

class Card:
    """playing card with a suit and rank"""
    
    def __init__(self, suit, rank):
        """
        initialize a card
        in:
            suit: The card suit (Hearts, Diamonds, Clubs, Spades)
            rank: The card rank (2-10, Jack, Queen, King, Ace)
        """
        self.suit = suit
        self.rank = rank
    
    def get_filename(self):
        """
        image filename for this card
        out:
            str: card image filename
        """

        rank_map = {
            'Ace': 'ace',
            'Jack': 'jack',
            'Queen': 'queen',
            'King': 'king'
        }
        suit_map = {
            'Hearts': 'hearts',
            'Diamonds': 'diamonds',
            'Clubs': 'clubs',
            'Spades': 'spades'
        }
        
        rank = rank_map.get(self.rank, self.rank)
        suit = suit_map.get(self.suit, self.suit.lower())
        
        return f"{rank}_of_{suit}.png"
    
    def value(self):
        """
        get value of the card for blackjack
        out:
            int: The value (1-11)
        """

        if self.rank in ['Jack', 'Queen', 'King']:
            return 10
        elif self.rank == 'Ace':
            return 11
        return int(self.rank)