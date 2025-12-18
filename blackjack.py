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
    Claude.ai

    My contributor(s) helped me:
    Complete the setup_ui function to create the GUI layout.
    - It was 1. helpful to understand and 2. very tedious to repeat all the formatting
    Helped with button configurations
    Helped debug the update_display to ensure prevention of duplicate card images.


Academic Integrity Statement:
    I have not used source code obtained from any unauthorized
    source, either modified or unmodified; nor have I provided
    another student access to my code.  The project I am
    submitting is my own original work.
"""

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random
import os

from blackjack_helpers import (
    calculate_hand_value,
    validate_bet,
    should_dealer_hit,
    determine_winner
)

from card import Card
from deck import Deck

class BlackjackGame:
    """Main game class that manages the GUI and game logic"""
    
    def __init__(self, root):
        """
        initialize the blackjack game
        
        In:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("Blackjack - ENGR 13300 Individual Project")
        self.root.geometry("1920x1080")
        self.root.configure(bg='#1a5c1a')
        
        #game variables
        self.balance = 1000
        self.current_bet = 0
        self.deck = None
        self.player_hand = []
        self.dealer_hand = []
        self.game_over = True
        self.round_count = 0
        
        #card image settings
        self.cards_dir = "cards"
        self.card_images = []
        
        #check if card images exist
        self.check_card_images()
        
        #setup the UI
        self.setup_ui()
        
        #initial display update
        self.update_display()
    
    def check_card_images(self):
        """check if card images exist and warn if not"""
        if not os.path.exists(self.cards_dir):
            msg = ("Card images not found!\n\n"
                   "Please make sure the 'cards' folder exists with all card images.")
            messagebox.showwarning("Card Images Missing", msg)
    
    def setup_ui(self):
        """setup all GUI elements"""
        #top frame - balance and bet display
        top_frame = tk.Frame(self.root, bg='#1a5c1a')
        top_frame.pack(pady=10)
        
        self.balance_label = tk.Label(
            top_frame, 
            text=f"Balance: ${self.balance}", 
            font=('Arial', 16, 'bold'), 
            bg='#1a5c1a', 
            fg='white'
        )
        self.balance_label.pack(side=tk.LEFT, padx=20)
        
        self.bet_label = tk.Label(
            top_frame, 
            text=f"Bet: ${self.current_bet}", 
            font=('Arial', 16, 'bold'), 
            bg='#1a5c1a', 
            fg='gold'
        )
        self.bet_label.pack(side=tk.LEFT, padx=20)
        
        self.round_label = tk.Label(
            top_frame, 
            text=f"Rounds: {self.round_count}", 
            font=('Arial', 16, 'bold'), 
            bg='#1a5c1a', 
            fg='cyan'
        )
        self.round_label.pack(side=tk.LEFT, padx=20)
        
        #dealer section, Claude started here
        dealer_frame = tk.Frame(self.root, bg='#1a5c1a')
        dealer_frame.pack(pady=15)
        
        tk.Label(
            dealer_frame, 
            text="Dealer", 
            font=('Arial', 18, 'bold'), 
            bg='#1a5c1a', 
            fg='white'
        ).pack()
        
        self.dealer_cards_frame = tk.Frame(dealer_frame, bg='#1a5c1a')
        self.dealer_cards_frame.pack(pady=5)
        
        self.dealer_score_label = tk.Label(
            dealer_frame, 
            text="", 
            font=('Arial', 14), 
            bg='#1a5c1a', 
            fg='white'
        )
        self.dealer_score_label.pack()
        
        #player section
        player_frame = tk.Frame(self.root, bg='#1a5c1a')
        player_frame.pack(pady=15)
        
        tk.Label(
            player_frame, 
            text="Player", 
            font=('Arial', 18, 'bold'), 
            bg='#1a5c1a', 
            fg='white'
        ).pack()
        
        self.player_cards_frame = tk.Frame(player_frame, bg='#1a5c1a')
        self.player_cards_frame.pack(pady=5)
        
        self.player_score_label = tk.Label(
            player_frame, 
            text="", 
            font=('Arial', 14), 
            bg='#1a5c1a', 
            fg='white'
        )
        self.player_score_label.pack()
        
        #status label
        self.status_label = tk.Label(
            self.root, 
            text="Place your bet to start!", 
            font=('Arial', 16, 'bold'), 
            bg='#1a5c1a', 
            fg='yellow'
        )
        self.status_label.pack(pady=15)
        
        #betting buttons
        bet_frame = tk.Frame(self.root, bg='#1a5c1a')
        bet_frame.pack(pady=10)
        
        tk.Label(
            bet_frame,
            text="Place Your Bet:",
            font=('Arial', 13, 'bold'),
            bg='#1a5c1a',
            fg='white'
        ).pack(pady=5)
        
        bet_buttons_frame = tk.Frame(bet_frame, bg='#1a5c1a')
        bet_buttons_frame.pack()
        
        bet_amounts = [10, 25, 50, 100]
        for amount in bet_amounts:
            btn = tk.Button(
                bet_buttons_frame, 
                text=f"${amount}", 
                width=8,
                height=2,
                command=lambda a=amount: self.place_bet(a),
                font=('Arial', 12, 'bold'), 
                bg='#FFD700',  # Gold color
                fg='black',
                activebackground='#FFA500',  # Orange when clicked
                relief=tk.RAISED,
                bd=3
            )
            btn.pack(side=tk.LEFT, padx=5)
        
        self.clear_bet_btn = tk.Button(
            bet_buttons_frame, 
            text="Clear Bet", 
            width=10,
            height=2,
            command=self.clear_bet, 
            font=('Arial', 12, 'bold'),
            bg='#DC143C',  # Crimson red
            fg='black',
            activebackground='#8B0000',  # Dark red when clicked
            relief=tk.RAISED,
            bd=3
        )
        self.clear_bet_btn.pack(side=tk.LEFT, padx=5)
        
        #action buttons
        action_frame = tk.Frame(self.root, bg='#1a5c1a')
        action_frame.pack(pady=15)
        
        tk.Label(
            action_frame,
            text="Game Actions:",
            font=('Arial', 13, 'bold'),
            bg='#1a5c1a',
            fg='white'
        ).pack(pady=5)
        
        action_buttons_frame = tk.Frame(action_frame, bg='#1a5c1a')
        action_buttons_frame.pack()
        
        self.deal_btn = tk.Button(
            action_buttons_frame, 
            text="DEAL", 
            width=12,
            height=2,
            command=self.deal_cards,
            font=('Arial', 14, 'bold'), 
            bg='#32CD32',  # Lime green
            fg='black',
            activebackground='#228B22',  # Forest green when clicked
            relief=tk.RAISED,
            bd=4
        )
        self.deal_btn.pack(side=tk.LEFT, padx=10)
        
        self.hit_btn = tk.Button(
            action_buttons_frame, 
            text="HIT", 
            width=12,
            height=2,
            command=self.hit,
            font=('Arial', 14, 'bold'), 
            bg='#4169E1',  # Royal blue
            fg='black',
            activebackground='#1E90FF',  # Dodger blue when clicked
            relief=tk.RAISED,
            bd=4,
            state=tk.DISABLED
        )
        self.hit_btn.pack(side=tk.LEFT, padx=10)
        
        self.stand_btn = tk.Button(
            action_buttons_frame, 
            text="STAND", 
            width=12,
            height=2,
            command=self.stand,
            font=('Arial', 14, 'bold'), 
            bg='#FF8C00',  # Dark orange
            fg='black',
            activebackground='#FF6347',  # Tomato when clicked
            relief=tk.RAISED,
            bd=4,
            state=tk.DISABLED
        )
        self.stand_btn.pack(side=tk.LEFT, padx=10)
        #Claude ended here
    
    def load_card_image(self, card, hidden=False):
        """
        load and return a card image from file
        in:
            card: card to load image for
            hidden: whether to show card back
        out:
            Image: PIL Image object
        """
        try:
            if hidden:
                filepath = os.path.join(self.cards_dir, "back.png")
            else:
                filepath = os.path.join(self.cards_dir, card.get_filename())
            
            img = Image.open(filepath)
            #resize to standard size
            img = img.resize((100, 140), Image.Resampling.LANCZOS)
            return img
        except FileNotFoundError:
            #placeholder if image not found
            return self.create_placeholder_card(card, hidden)
    
    def create_placeholder_card(self, card, hidden=False):
        """
        create a placeholder card if file missing
        in:
            card: The card to create placeholder for
            hidden: Whether this is a card back
        out:
            Image: PIL Image object
        """
        from PIL import ImageDraw
        
        width, height = 100, 140
        
        if hidden:
            img = Image.new('RGB', (width, height), '#0066cc')
            draw = ImageDraw.Draw(img)
            draw.rectangle([10, 10, width-10, height-10], outline='white', width=3)
        else:
            img = Image.new('RGB', (width, height), 'white')
            draw = ImageDraw.Draw(img)
            draw.rectangle([0, 0, width-1, height-1], outline='black', width=2)
            
            #text representation
            color = 'red' if card.suit in ['Hearts', 'Diamonds'] else 'black'
            text = f"{card.rank[0]}"
            draw.text((40, 60), text, fill=color)
        
        return img
    
    def create_card_image_widget(self, card, parent_frame, hidden=False):
        """
        create a Tkinter label with card image
        in:
            card: card to display
            hidden: whether to hide the card
        out:
            Label: Tkinter Label widget with card image
        """
        img = self.load_card_image(card, hidden)
        photo = ImageTk.PhotoImage(img)

        #store reference to prevent garbage collection
        self.card_images.append(photo)
        
        #create label in the appropriate frame, not self.root
        label = tk.Label(parent_frame, image=photo, bg='#1a5c1a', borderwidth=0)
        label.image = photo
        return label
    
    def place_bet(self, amount):
        """
        place or increase a bet
        in:
            amount: Amount to add to current bet
        """
        #can only bet when round is over
        if not self.game_over:
            self.status_label.config(text="Finish current round first!")
            return
        
        #validate bet using helper
        is_valid, error_msg = validate_bet(self.current_bet, amount, self.balance)
        
        if is_valid:
            self.current_bet += amount
            #just update bet label, don't redraw everything
            self.bet_label.config(text=f"Bet: ${self.current_bet}")
            self.status_label.config(text=f"Bet placed: ${self.current_bet}")
        else:
            #display error message
            self.status_label.config(text=error_msg)
            messagebox.showwarning("Invalid Bet", error_msg)
    
    def clear_bet(self):
        """clear current bet"""
        if self.game_over:
            self.current_bet = 0
            #just update bet label, don't redraw everything
            self.bet_label.config(text=f"Bet: ${self.current_bet}")
            self.status_label.config(text="Bet cleared. Place your bet!")
    
    def deal_cards(self):
        """start new round dealing initial cards"""
        #error check: ensure bet is placed
        if self.current_bet == 0:
            self.status_label.config(text="Place a bet first!")
            messagebox.showwarning("No Bet", "You must place a bet before dealing!")
            return
        
        #error check: ensure sufficient balance
        if self.current_bet > self.balance:
            self.status_label.config(text="Insufficient balance!")
            messagebox.showwarning("Insufficient Funds", f"You only have ${self.balance}")
            return
        
        #clear old hands
        self.player_hand.clear()
        self.dealer_hand.clear()

        self.update_display()
        
        #create new shuffled deck
        self.deck = Deck()
        print(f"New deck created with {self.deck.cards_remaining()} cards")
        
        #deal initial cards (2 to player, 2 to dealer) alternating
        self.player_hand.append(self.deck.deal())
        self.dealer_hand.append(self.deck.deal())
        self.player_hand.append(self.deck.deal())
        self.dealer_hand.append(self.deck.deal())
        
        print(f"Cards dealt. Deck now has {self.deck.cards_remaining()} cards")
        print(f"Player hand size: {len(self.player_hand)}, Dealer hand size: {len(self.dealer_hand)}")
        
        #update game state
        self.game_over = False
        self.round_count += 1
        
        #update button states
        self.deal_btn.config(state=tk.DISABLED)
        self.hit_btn.config(state=tk.NORMAL)
        self.stand_btn.config(state=tk.NORMAL)
        
        #update display
        self.update_display()
        self.status_label.config(text="Your turn! Hit or Stand?")
        
        #check for immediate blackjack
        if calculate_hand_value(self.player_hand) == 21:
            self.stand()
    
    def hit(self):
        """player draws another card"""
        #deal one more card to player
        new_card = self.deck.deal()
        self.player_hand.append(new_card)
        
        #update display
        self.update_display()
        
        #check if player bust
        player_value = calculate_hand_value(self.player_hand)
        if player_value > 21:
            self.end_game("Bust! You lose.", won=False)
        elif player_value == 21:
            self.stand()
    
    def stand(self):
        """player stands - dealer plays their hand"""
        #dealer plays according to rules
        dealer_value = calculate_hand_value(self.dealer_hand)
        
        #dealer hits while value < 17
        while should_dealer_hit(dealer_value):
            new_card = self.deck.deal()
            self.dealer_hand.append(new_card)
            dealer_value = calculate_hand_value(self.dealer_hand)
        
        #mark game as over
        self.game_over = True
        
        #update display to show dealer's hidden card
        self.update_display()
        
        #determine winner
        player_value = calculate_hand_value(self.player_hand)
        player_busted = player_value > 21
        dealer_busted = dealer_value > 21
        
        result = determine_winner(player_value, dealer_value, 
                                   player_busted, dealer_busted)
        
        #end game with message
        if result == 'win':
            self.end_game("You win!", won=True)
        elif result == 'lose':
            self.end_game("Dealer wins!", won=False)
        else:
            self.end_game("Push! It's a tie.", push=True)
    
    def end_game(self, message, won=False, push=False):
        """
        end the current round and update balance
        in:
            message: Result message to display
            won: Whether player won
            push: Whether it's a tie
        """
        self.game_over = True
        
        #calculate winnings/losses
        if won:
            #check for blackjack (nat 21 with 2 cards pays 1.5x)
            player_value = calculate_hand_value(self.player_hand)
            if len(self.player_hand) == 2 and player_value == 21:
                winnings = int(self.current_bet * 1.5)
                self.balance += winnings
                message = f"Blackjack! You win ${winnings} (1.5x)!"
            else:
                self.balance += self.current_bet
                message = f"You win ${self.current_bet}!"
        elif push:
            #push - bet is returned, no update to balance
            message = "Push! Bet returned."
        else:
            #loss
            self.balance -= self.current_bet
            message = f"You lose ${self.current_bet}."
        
        #reset bet
        self.current_bet = 0
        
        #update status
        self.status_label.config(text=message)
        
        #reset button states
        self.deal_btn.config(state=tk.NORMAL)
        self.hit_btn.config(state=tk.DISABLED)
        self.stand_btn.config(state=tk.DISABLED)
        
        #update display
        self.update_display()
        
        #check if player is out of money
        if self.balance <= 0:
            response = messagebox.askyesno(
                "Game Over", 
                "You're out of money! Would you like to restart with $1000?"
            )
            if response:
                self.balance = 1000
                self.round_count = 0
                #just update labels, don't redraw cards since hands are empty
                self.balance_label.config(text=f"Balance: ${self.balance}")
                self.round_label.config(text=f"Rounds: {self.round_count}")
            else:
                self.root.quit()
    
    def update_display(self):
        """update all display elements"""
        #update labels
        self.balance_label.config(text=f"Balance: ${self.balance}")
        self.bet_label.config(text=f"Bet: ${self.current_bet}")
        self.round_label.config(text=f"Rounds: {self.round_count}")
        
        #clear old cards first
        self.card_images.clear()
        
        #destroy all existing card widgets to prevent duplicates
        for widget in self.dealer_cards_frame.winfo_children():
            widget.destroy()
        for widget in self.player_cards_frame.winfo_children():
            widget.destroy()
        
        #display dealer cards
        for i, card in enumerate(self.dealer_hand):
            #hide second dealer card if game is still active
            hidden = (i == 1 and not self.game_over)
            label = self.create_card_image_widget(card, self.dealer_cards_frame, hidden)
            label.pack(side=tk.LEFT, padx=3)
        
        #display player cards
        for card in self.player_hand:
            label = self.create_card_image_widget(card, self.player_cards_frame)
            label.pack(side=tk.LEFT, padx=3)
        
        #update score labels
        if len(self.dealer_hand) > 0:
            if self.game_over:
                dealer_value = calculate_hand_value(self.dealer_hand)
                self.dealer_score_label.config(text=f"Score: {dealer_value}")
            else:
                #show first card value
                visible_value = self.dealer_hand[0].value()
                self.dealer_score_label.config(text=f"Score: {visible_value} + ?")
        else:
            self.dealer_score_label.config(text="")
        
        if len(self.player_hand) > 0:
            player_value = calculate_hand_value(self.player_hand)
            self.player_score_label.config(text=f"Score: {player_value}")
        else:
            self.player_score_label.config(text="")

#main program

def main():
    """Main function to start the game"""
    root = tk.Tk()
    game = BlackjackGame(root)
    root.mainloop()


if __name__ == '__main__':
    main()