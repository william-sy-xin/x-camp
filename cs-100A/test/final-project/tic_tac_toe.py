import turtle as t

s = t.Screen()

# split the board to 9 cells
board = {}
for i in range(1, 10):
    board[i] = None

# game state
current_player = "X"
game_over = False
player_x_name = "Player 1"
player_o_name = "Player 2"

# Winning conditions pool (list of sets)
WINNING_POOL = [
    {1, 2, 3}, {4, 5, 6}, {7, 8, 9},  # Rows
    {1, 4, 7}, {2, 5, 8}, {3, 6, 9},  # Columns
    {1, 5, 9}, {3, 5, 7}              # Diagonals
]

# cell edges by vertex boundary ranges (x_min, x_max, y_min, y_max)
CELL_BOUNDS = {
    1: (-200, -100, 0, 100),        # Top-Left
    2: (-100, 0, 0, 100),           # Top-Center
    3: (0, 100, 0, 100),            # Top-Right
    4: (-200, -100, -100, 0),       # Middle-Left
    5: (-100, 0, -100, 0),          # Center
    6: (0, 100, -100, 0),           # Middle-Right
    7: (-200, -100, -200, -100),    # Bottom-Left
    8: (-100, 0, -200, -100),       # Bottom-Center
    9: (0, 100, -200, -100)         # Bottom-Right
}

# Centers of cell from 1-9,
CELL_CENTERS = {
    1: (-150, 50),
    2: (-50, 50),
    3: (50, 50),
    4: (-150, -50),
    5: (-50, -50),
    6: (50, -50),
    7: (-150, -150),
    8: (-50, -150),
    9: (50, -150)
}


def tic_tac_toe_map():
    # starting points is the left-bottom corner (-200, -200)
    t.width(2)
    t.speed(0)
    t.pu()
    t.goto(-200, -200)
    t.pd()

    # Draw the outer square border, 4 sides
    for i in range(4):
        t.fd(300)
        t.lt(90)

    # Draw "#" shape pattern: two horizontal lines, two vertical lines
    t.setheading(90)
    t.fd(100)
    t.setheading(0)
    t.fd(300)

    t.setheading(90)
    t.fd(100)
    t.setheading(180)
    t.fd(300)

    t.setheading(90)
    t.fd(100)
    t.setheading(0)
    t.fd(200)

    t.setheading(270)
    t.fd(300)
    t.setheading(180)
    t.fd(100)
    t.setheading(90)
    t.fd(300)
    t.pu()


def tic_tac_toe_X(center_x, center_y):
    # Draw "X" in the cell, MUST be at the cell center.
    t.pu()
    # Move to the start point: offset toward the top-left from the center
    t.goto(center_x - 30, center_y + 30)
    t.pd()
    t.width(3)
    t.pencolor("red")
    t.setheading(-45)
    t.fd(85)

    t.pu()
    # Move to the start point of the second line: bottom-left
    t.goto(center_x - 30, center_y - 30)
    t.pd()
    t.setheading(45)
    t.fd(85)
    t.pu()


def tic_tac_toe_O(center_x, center_y):
    # Draw "O" in the cell, MUST be at the cell center. best radiance is 38, such that the diameter of "O" is 76
    t.pu()
    # Offset by radius (38) so circle center lands on (center_x, center_y)
    t.goto(center_x, center_y - 38)
    t.pd()
    t.width(3)
    t.pencolor("blue")
    t.setheading(0)
    t.circle(38)
    t.pu()


def show_message(msg):
    # show who wins
    s.title(msg)


def click_cell(x, y):
    # Determines cell (1-9) was clicked using vertex boundary ranges."""
    for cell_id, (x_min, x_max, y_min, y_max) in CELL_BOUNDS.items():
        if x_min <= x <= x_max and y_min <= y <= y_max:
            return cell_id
    return None


def check_win():
    """Evaluate win/tie conditions using traditional loops and WINNING_POOL."""
    # Collect positions occupied by X using a standard loop
    x_positions = set()
    for pos, mark in board.items():
        if mark == "X":
            x_positions.add(pos)

    # Collect positions occupied by O using a standard loop
    o_positions = set()
    for pos, mark in board.items():
        if mark == "O":
            o_positions.add(pos)

    # Check winning combos
    for combo in WINNING_POOL:
        if combo.issubset(x_positions):
            return "X"
        if combo.issubset(o_positions):
            return "O"

    # Traditional loop to check if board is full (no None values remaining)
    board_is_full = True
    for mark in board.values():
        if mark is None:
            board_is_full = False
            break

    if board_is_full:
        return "Tie"

    return None


def on_board_click(x, y):
    # round play
    global current_player, game_over

    if game_over:
        return

    # Identify the clicked cell (1-9)
    cell_id = click_cell(x, y)
    if cell_id is None:
        return

    # Traditional validation: ignore if cell is already occupied (not None)
    if board[cell_id] is not None:
        return

    board[cell_id] = current_player
    center_x, center_y = CELL_CENTERS[cell_id]

    # round play, play "x", or play "o"
    if current_player == "X":
        tic_tac_toe_X(center_x, center_y)
    else:
        tic_tac_toe_O(center_x, center_y)

    # Check win/tie status
    result = check_win()
    if result is not None:
        game_over = True
        if result == "Tie":
            show_message("Tie Game!")
        elif result == "X":
            show_message(f"{player_x_name} (X) Wins!")
        else:
            show_message(f"{player_o_name} (O) Wins!")
        return

    # Switch turns (PVP)
    if current_player == "X":
        current_player = "O"
        show_message(f"Turn: {player_o_name} (O)")
    else:
        current_player = "X"
        show_message(f"Turn: {player_x_name} (X)")


def ask_player_names():
    # show textbox for names
    global player_x_name, player_o_name
    name1 = s.textinput("Player Name", "Enter Player 1 Name (Plays as X):")
    name2 = s.textinput("Player Name", "Enter Player 2 Name (Plays as O):")
    if name1 and name1.strip():
        player_x_name = name1.strip()
    if name2 and name2.strip():
        player_o_name = name2.strip()


# run game
t.hideturtle()
ask_player_names()
tic_tac_toe_map()
show_message(f"Game Started! Turn: {player_x_name} (X)")

s.onclick(on_board_click)
s.mainloop()