"""
Course Number: ENGR 13300
Semester: Fall 2025

Description:
   This module contains helper functions for the Blackjack game,
   including hand value calculation, bet validation, dealer logic,
   and winner determination.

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


def calculate_hand_value(hand):
    """
    calculates total hand value, adjusting for Aces
    in:
        hand: List of Card objects
    out:
        int: The total value of the hand
    """
    total = 0
    ace_count = 0

    for card in hand:
        total += card.value()
        if card.rank == 'Ace':
            ace_count += 1
    
    while total > 21 and ace_count > 0:
        total -= 10
        ace_count -= 1
    
    return total


def validate_bet(current_bet, bet_amount, balance):
    """
    validates a bet is within limits (not exceeding balance and non-negative)
    in:
        current_bet: current bet
        bet_amount: amount to add to bet
        balance: current balance
    out:
        tuple: (is_valid, error_message)
    """
    new_bet = current_bet + bet_amount
    
    if new_bet > balance:
        return False, f"Insufficient funds! You only have ${balance}."
    
    if bet_amount < 0:
        return False, "Bet amount must be positive!"
    
    return True, ""


def should_dealer_hit(hand_value):
    """
    should dea;ler hit based on casino rules
    in:
        hand_value: current value of dealer hand
    out:
        bool: true if dealer should, False otherwise
    """

    return hand_value < 17


def determine_winner(player_value, dealer_value, player_busted, dealer_busted):
    """
    determine round winner  
    in:
        player_value: player hand value
        dealer_value: dealer hand value
        player_busted: player bust
        dealer_busted: dealer bust
    out:
        str: Result message ('win', 'lose', 'push')
    """
    if player_busted:
        return 'lose'
    elif dealer_busted:
        return 'win'
    elif player_value > dealer_value:
        return 'win'
    elif dealer_value > player_value:
        return 'lose'
    else:
        return 'push'