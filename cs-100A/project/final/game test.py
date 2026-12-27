import tkinter as tk
from tkinter import simpledialog, messagebox
import random
# ##########################################################
#  ⬇️⬇️⬇️  ENGINE — table tools (provided by teacher)  ⬇️⬇️⬇️
#  You do NOT need to change anything here. Tools you can call:
#     open_table()                       open the casino table window
#     clear_table()                      wipe the table clean
#     draw_one_card(x, y, rank, suit)    draw one face-up card
#     draw_back(x, y)                    draw one face-DOWN card (the back)
#     show_text(x, y, words)             write a line of text
#     ask_player()                       pop up "Hit or Stand?"; returns what the player typed
#     ask_yes_no()                       pop up "Play again?"; returns what the player typed
#     ask_bet(chips)                     pop up "Place your bet"; returns a valid bet (int)
#     show_result(words)                 pop up the final result
#     draw_hand(hand, y)                 draw a whole row of cards at height y
#     draw_hand_hide_first(hand, y)      draw a row, but the FIRST card is face-down
#     ai_should_hit(hand)                a SMART dealer brain: returns True if it should
#                                        take another card, False if it should stop
#     keep_open()                        keep the window on screen
# ##########################################################
_CANVAS_W = 800
_CANVAS_H = 500
_CARD_W = 115
_CARD_H = 161
_FELT = "#0b6e3b"
_CARD_BG = "#fdfdf7"
_RED = "#c0392b"
_BLACK = "#1c1c1c"
_win = None
_canvas = None
def open_table():
    global _win, _canvas
    _win = tk.Tk()
    _win.title("BLACKJACK / 21")
    _win.configure(bg=_FELT)
    _win.resizable(False, False)
    _canvas = tk.Canvas(_win, width=_CANVAS_W, height=_CANVAS_H,
                        bg=_FELT, highlightthickness=0)
    _canvas.pack(padx=16, pady=16)
    _win.update_idletasks()
    w, h = _win.winfo_width(), _win.winfo_height()
    sw, sh = _win.winfo_screenwidth(), _win.winfo_screenheight()
    _win.geometry(f"+{int((sw - w) / 2)}+{int((sh - h) / 2)}")
def clear_table():
    _canvas.delete("all")
def draw_one_card(x, y, rank, suit):
    _canvas.create_rectangle(x, y, x + _CARD_W, y + _CARD_H,
                             fill=_CARD_BG, outline="#888", width=1)
    color = _RED if suit in ["♥", "♦"] else _BLACK
    _canvas.create_text(x + 20, y + 22, text=rank, fill=color,
                        font=("Arial", 22, "bold"))
    _canvas.create_text(x + _CARD_W / 2, y + _CARD_H / 2,
                        text=suit, fill=color, font=("Arial", 48))
    _canvas.create_text(x + _CARD_W - 20, y + _CARD_H - 22,
                        text=rank, fill=color, font=("Arial", 22, "bold"))
def draw_back(x, y):
    _canvas.create_rectangle(x, y, x + _CARD_W, y + _CARD_H,
                             fill=_CARD_BG, outline="#888", width=1)
    _canvas.create_rectangle(x + 8, y + 8, x + _CARD_W - 8, y + _CARD_H - 8,
                             fill="#2c3e50", outline="")
    _canvas.create_text(x + _CARD_W / 2, y + _CARD_H / 2,
                        text="?", fill="#ecf0f1", font=("Arial", 40, "bold"))
def show_text(x, y, words):
    _canvas.create_text(x, y, text=words, fill="#ffffff",
                        font=("Arial", 18, "bold"))
def ask_player():
    _win.update()
    answer = simpledialog.askstring(
        "Your turn",
        "What do you want to do?\n\nType 1 = Hit (take a card)\nType 2 = Stand (stop)",
        parent=_win)
    if answer is None:
        return "2"
    return answer.strip()
def ask_yes_no():
    _win.update()
    answer = simpledialog.askstring(
        "Play again?",
        "Do you want to play another round?\n\nType 1 = Yes (play again)\nType 2 = No (stop)",
        parent=_win)
    if answer is None:
        return "2"
    return answer.strip()
def ask_bet(chips):
    # Ask the player how many chips to bet. Keeps asking until the answer
    # is a whole number between 1 and how many chips they have.
    # Returns the bet as an int. (You do NOT need to change this.)
    while True:
        _win.update()
        answer = simpledialog.askstring(
            "Place your bet",
            f"You have {chips} chips.\n\nHow many chips do you want to bet?",
            parent=_win)
        if answer is None:
            return 1
        answer = answer.strip()
        if answer.isdigit():
            bet = int(answer)
            if 1 <= bet <= chips:
                return bet
def show_result(words):
    _win.update()
    messagebox.showinfo("Game Over", words, parent=_win)
def draw_hand(hand, y):
    gap = _CARD_W + 20
    n = len(hand)
    total_w = n * _CARD_W + (n - 1) * 20
    start_x = (800 - total_w) / 2
    for i in range(n):
        x = start_x + i * gap
        draw_one_card(x, y, hand[i][0], hand[i][1])
def draw_hand_hide_first(hand, y):
    gap = _CARD_W + 20
    n = len(hand)
    total_w = n * _CARD_W + (n - 1) * 20
    start_x = (800 - total_w) / 2
    for i in range(n):
        x = start_x + i * gap
        if i == 0:
            draw_back(x, y)
        else:
            draw_one_card(x, y, hand[i][0], hand[i][1])
def _ai_card_value(rank):
    if rank == "A":
        return 11
    elif rank in ["J", "Q", "K"]:
        return 10
    else:
        return int(rank)
def _ai_hand_value(hand):
    total = 0
    for card in hand:
        total = total + _ai_card_value(card[0])
    return total
def ai_should_hit(hand):
    # A smart dealer brain. It works out the chance the next card
    # would make the hand bust, and only takes a card when that
    # chance is below 50%. (You do NOT need to understand the math.)
    value = _ai_hand_value(hand)
    if value >= 21:
        return False
    card_points = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]
    bust = 0
    for p in card_points:
        if value + p > 21:
            bust = bust + 1
    bust_chance = bust / len(card_points)
    return bust_chance < 0.5
def keep_open():
    _win.mainloop()
# ##########################################################
#  ⬆️⬆️⬆️  END OF ENGINE  ⬆️⬆️⬆️
#  ⬇️⬇️⬇️  YOUR CODE STARTS HERE — the part you write today  ⬇️⬇️⬇️
# ##########################################################
# --- 5-4  Win or Bust: reach the goal, or run out of chips ---
def card_value(rank):
    if rank == "A":
        return 11
    elif rank == "J" or rank == "Q" or rank == "K":
        return 10
    else:
        return int(rank)

def get_value(hand):
    total = 0
    for i in range(len(hand)):
        total = total + card_value(hand[i][0])
    return total

def create_deck():
    ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    suits = ["♠", "♥", "♦", "♣"]
    deck = []
    for suit in suits:
        for rank in ranks:
            deck.append([rank, suit])
    random.shuffle(deck)
    return deck

def refresh(player, dealer, hide_dealer):
    clear_table()
    if hide_dealer:
        show_text(400, 30, "Dealer   total: ?")
        draw_hand_hide_first(dealer, 55)
    else:
        show_text(400, 30, f"Dealer   total: {get_value(dealer)}")
        draw_hand(dealer, 55)
    show_text(400, 262, f"You   total: {get_value(player)}")
    draw_hand(player, 287)

# ##########################################################
#  GIVEN - just call it.  play_round() plays ONE whole round
#  and returns the result text. You do NOT need to change it.
# ##########################################################
def play_round():
    deck = create_deck()
    player = []
    dealer = []
    player.append(deck.pop())
    player.append(deck.pop())
    dealer.append(deck.pop())
    dealer.append(deck.pop())

    player_busted = False
    while True:
        refresh(player, dealer, True)
        if get_value(player) > 21:
            player_busted = True
            break
        command = ask_player()
        if command == "1":
            player.append(deck.pop())
        elif command == "2":
            break

    if not player_busted:
        while get_value(dealer) < 17:
            dealer.append(deck.pop())

    refresh(player, dealer, False)

    player_total = get_value(player)
    dealer_total = get_value(dealer)

    if player_busted:
        result = "You busted. Dealer wins!"
    elif dealer_total > 21:
        result = "Dealer busted. You win!"
    elif player_total > dealer_total:
        result = "You are closer to 21. You win!"
    elif dealer_total > player_total:
        result = "Dealer is higher. Dealer wins!"
    else:
        result = "It's a TIE!"

    show_text(400, 470, result)
    show_result(result)
    return result
# ##########################################################
#  END OF GIVEN
# ##########################################################


open_table()

chips = 100
GOAL = 200
while True:
    bet = ask_bet(chips)
    result = play_round()
    if "You win" in result:
        chips = chips + bet
    elif "Dealer wins" in result:
        chips = chips - bet
    show_text(400, 490, f"Chips: {chips}   (Goal: {GOAL})")

    # Task: end the game in two cases.
    if chips <= 0:                      # ① no chips left -> game over
        show_result("Game Over! You ran out of chips.")
        break
    if chips >= GOAL:                      # ② reached the goal -> you win the whole game!
        show_result(f"Amazing! You reached {GOAL} chips. YOU WIN!")
        break

    again = ask_yes_no()
    if again == "2":
        break

keep_open()
