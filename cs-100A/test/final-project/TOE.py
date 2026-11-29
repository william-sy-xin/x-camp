# Import Python's built-in turtle graphics library
import turtle
# Import random library for fallback/random moves by the AI
import random

# ==========================================
# Global Constants & Configurations
# ==========================================
# Define the pixel width and height of each individual square cell
CELL_SIZE = 120
# Define the half-width extent of the board from origin (0, 0): 1.5 cells (180 pixels)
# Board coordinates span x: [-180, 180], y: [-180, 180]
BOARD_EXTENT = CELL_SIZE * 1.5
# Line color for the grid dividers (dark gray)
LINE_COLOR = "#333333"
# Color for player X marks (coral red)
X_COLOR = "#E74C3C"
# Color for player O marks (sky blue)
O_COLOR = "#3498DB"
# Color for the line connecting 3 winning marks (bright green)
HIGHLIGHT_COLOR = "#2ECC71"

# ==========================================
# Global State Dictionary (Model Layer)
# ==========================================
state = {
    # 3x3 board matrix; initially, every cell is None (unoccupied)
    "board": [[None, None, None] for _ in range(3)],
    # Track whose turn it is; 'X' plays first by default
    "current_turn": "X",
    # Game mode: 1 represents Player vs Player (PvP), 2 represents Player vs AI (PvAI)
    "mode": 1,
    # Player names dictionary corresponding to marks 'X' and 'O'
    "players": {"X": "Player 1", "O": "Player 2"},
    # Flag indicating whether the game has reached an end state (win or tie)
    "game_over": False,
    # Mutex click lock: True when AI is processing to prevent race conditions or misclicks
    "lock": False
}

# Global handles for turtle and screen objects
# Pen dedicated solely to rendering the static grid lines
pen_grid = None
# Pen dedicated to drawing X/O marks and the winning strike line
pen_draw = None
# Pen dedicated to updating status and announcement texts above the board
pen_ui = None
# Turtle screen window handle
screen = None

# ==========================================
# 1. Initialization & Dialog Interaction
# ==========================================


def setup_game_mode():
    """Display modal input dialogs via screen.textinput() to collect game setup."""
    # Prompt for game mode selection
    mode_input = screen.textinput(
        "Game Mode", "Select mode:\n1: Player vs Player (PvP)\n2: Player vs AI (PvAI)")
    # Check if the user selected or typed "2" (with whitespace stripping for safety)
    if mode_input and mode_input.strip() == "2":
        # Update mode to Player vs AI
        state["mode"] = 2
        # Prompt for Player 1's name
        p1 = screen.textinput("Player Name", "Enter Player Name (Plays as X):")
        # Use provided name or fall back to default "Player"
        state["players"]["X"] = p1.strip() if p1 and p1.strip() else "Player"
        # Player O is assigned to the AI
        state["players"]["O"] = "Smart AI"
    else:
        # Fall back to PvP mode (covers typing "1", canceling, or invalid input)
        state["mode"] = 1
        # Prompt for both player names
        p1 = screen.textinput(
            "Player 1 Name", "Enter Player 1 Name (Plays as X):")
        p2 = screen.textinput(
            "Player 2 Name", "Enter Player 2 Name (Plays as O):")
        state["players"]["X"] = p1.strip() if p1 and p1.strip() else "Player 1"
        state["players"]["O"] = p2.strip() if p2 and p2.strip() else "Player 2"


def init_screen():
    """Initialize the canvas window and configure dedicated turtle pens."""
    # Reference the global variables declared at top-level
    global screen, pen_grid, pen_draw, pen_ui
    # Instantiate the Screen object
    screen = turtle.Screen()
    # Set window dimensions: 500px wide, 560px high (leaving top space for UI text)
    screen.setup(width=500, height=560)
    # Set the window title
    screen.title("Tic-Tac-Toe (Turtle Implementation)")
    # Disable automatic screen updates; commands render in memory until turtle.update() is invoked
    turtle.tracer(0)

    # Factory helper function to instantiate pre-configured pens
    def make_pen():
        p = turtle.Turtle()
        # Hide turtle cursor shape
        p.hideturtle()
        # Set drawing speed to instantaneous
        p.speed(0)
        # Keep pen up by default to avoid accidental trace lines
        p.penup()
        return p

    # Instantiate the three single-responsibility pens
    pen_grid = make_pen()
    pen_draw = make_pen()
    pen_ui = make_pen()

# ==========================================
# 2. Visual Rendering (View Layer)
# ==========================================


def draw_grid():
    """Draw the four dividing lines of the 3x3 grid centered at (0, 0)."""
    # Set grid line width
    pen_grid.pensize(5)
    # Set grid line color
    pen_grid.pencolor(LINE_COLOR)

    # Draw two vertical dividing lines at x = -60 and x = +60
    for x in [-CELL_SIZE / 2, CELL_SIZE / 2]:
        pen_grid.penup()
        # Move to the top of the vertical line (x, 180)
        pen_grid.goto(x, BOARD_EXTENT)
        pen_grid.pendown()
        # Draw down to the bottom of the vertical line (x, -180)
        pen_grid.goto(x, -BOARD_EXTENT)

    # Draw two horizontal dividing lines at y = -60 and y = +60
    for y in [-CELL_SIZE / 2, CELL_SIZE / 2]:
        pen_grid.penup()
        # Move to the left end of the horizontal line (-180, y)
        pen_grid.goto(-BOARD_EXTENT, y)
        pen_grid.pendown()
        # Draw right to the end of the horizontal line (180, y)
        pen_grid.goto(BOARD_EXTENT, y)

    # Flush changes to the display buffer
    turtle.update()


def draw_x(center_x, center_y):
    """Draw an 'X' mark centered at the coordinate (center_x, center_y)."""
    # Set stroke thickness for X
    pen_draw.pensize(6)
    # Set stroke color for X
    pen_draw.pencolor(X_COLOR)
    # Radial offset from center to the four diagonal endpoints
    offset = CELL_SIZE * 0.28

    # Draw the first diagonal stroke: bottom-left to top-right
    pen_draw.penup()
    pen_draw.goto(center_x - offset, center_y - offset)
    pen_draw.pendown()
    pen_draw.goto(center_x + offset, center_y + offset)

    # Draw the second diagonal stroke: top-left to bottom-right
    pen_draw.penup()
    pen_draw.goto(center_x - offset, center_y + offset)
    pen_draw.pendown()
    pen_draw.goto(center_x + offset, center_y - offset)

    # Render updates to canvas
    turtle.update()


def draw_o(center_x, center_y):
    """Draw an 'O' circle mark centered at (center_x, center_y)."""
    # Define radius of the circle
    radius = CELL_SIZE * 0.28
    # Set stroke thickness for O
    pen_draw.pensize(6)
    # Set stroke color for O
    pen_draw.pencolor(O_COLOR)

    # Key Turtle nuance:
    # turtle.circle(r) places the circle's center at distance r to the pen's left.
    # To place the center at (center_x, center_y), move to (center_x, center_y - radius) first.
    pen_draw.penup()
    pen_draw.goto(center_x, center_y - radius)
    pen_draw.pendown()
    # Face East (heading 0) to ensure standard counter-clockwise rendering
    pen_draw.setheading(0)
    pen_draw.circle(radius)

    # Render updates to canvas
    turtle.update()


def draw_winning_line(start_pos, end_pos):
    """Draw a thick highlight line across the centers of the three winning cells."""
    # Set stroke width for the strike line
    pen_draw.pensize(8)
    # Set strike line color to highlight green
    pen_draw.pencolor(HIGHLIGHT_COLOR)
    # Move pen to center coordinates of starting cell
    pen_draw.penup()
    pen_draw.goto(start_pos[0], start_pos[1])
    # Draw line directly to center coordinates of end cell
    pen_draw.pendown()
    pen_draw.goto(end_pos[0], end_pos[1])
    # Render updates to canvas
    turtle.update()


def update_ui_message(text):
    """Display status or victory messages above the game board."""
    # Clear previously written text
    pen_ui.clear()
    pen_ui.penup()
    # Position pen in the blank header area above the board
    pen_ui.goto(0, BOARD_EXTENT + 25)
    # Set text color
    pen_ui.color("#2C3E50")
    # Draw centered text
    pen_ui.write(text, align="center", font=("Arial", 16, "bold"))
    # Render updates to canvas
    turtle.update()

# ==========================================
# 3. Game Logic & State Management (Model Layer)
# ==========================================


def check_winner(board):
    """
    Check the board state across rows, columns, and diagonals.
    Return values:
    - Win: ('X' or 'O', (start_row, start_col), (end_row, end_col))
    - Tie: ('Tie', None, None)
    - Ongoing: (None, None, None)
    """
    # 1. Check all 3 horizontal rows
    for r in range(3):
        # First cell is non-empty and all 3 cells in row share the same value
        if board[r][0] and board[r][0] == board[r][1] == board[r][2]:
            return board[r][0], (r, 0), (r, 2)

    # 2. Check all 3 vertical columns
    for c in range(3):
        # Top cell is non-empty and all 3 cells in column share the same value
        if board[0][c] and board[0][c] == board[1][c] == board[2][c]:
            return board[0][c], (0, c), (2, c)

    # 3. Check main diagonal (top-left to bottom-right: (0,0) -> (1,1) -> (2,2))
    if board[0][0] and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0], (0, 0), (2, 2)

    # 4. Check anti-diagonal (top-right to bottom-left: (0,2) -> (1,1) -> (2,0))
    if board[0][2] and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2], (0, 2), (2, 0)

    # 5. Check if board is completely full (tie game)
    is_full = all(board[r][c] is not None for r in range(3) for c in range(3))
    if is_full:
        return 'Tie', None, None

    # No win and board not full: game is still ongoing
    return None, None, None

# ==========================================
# 4. Coordinate Mapping & Event Handling (Controller Layer)
# ==========================================


def screen_to_grid(x, y):
    """
    Map continuous screen pixel coordinates (x, y) into discrete indices (row, col).
    Returns (None, None) if the click lies outside the board bounds.
    """
    # Ignore clicks outside the effective [-180, 180] board boundary
    if abs(x) > BOARD_EXTENT or abs(y) > BOARD_EXTENT:
        return None, None

    # Column calculation (left to right):
    # x spans [-180, 180]; shifting by +180 moves range to [0, 360]
    # Floor-dividing by CELL_SIZE (120) yields column indices: 0, 1, 2
    col = int((x + BOARD_EXTENT) // CELL_SIZE)

    # Row calculation (screen y is positive upward, while matrix rows index 0 downward):
    # Subtract y from +180 to invert orientation into a [0, 360] downward distance
    # Floor-dividing by 120 yields top=0, center=1, bottom=2
    row = int((BOARD_EXTENT - y) // CELL_SIZE)

    # Clamp index boundaries to guard edge clicks on boundaries (e.g., exactly 180px)
    col = min(max(col, 0), 2)
    row = min(max(row, 0), 2)
    return row, col


def grid_to_center(row, col):
    """
    Convert discrete grid indices (row, col) back to canvas center pixels (center_x, center_y).
    col mapping: 0 -> -120,  1 -> 0,  2 -> 120
    row mapping: 0 ->  120,  1 -> 0,  2 -> -120
    """
    center_x = (col - 1) * CELL_SIZE
    center_y = (1 - row) * CELL_SIZE
    return center_x, center_y


def place_piece(row, col, player):
    """Commit move to state board matrix and trigger graphical rendering."""
    # Write to underlying model
    state["board"][row][col] = player
    # Retrieve center coordinates of target cell
    cx, cy = grid_to_center(row, col)
    # Render shape corresponding to current active player
    if player == 'X':
        draw_x(cx, cy)
    else:
        draw_o(cx, cy)


def evaluate_and_advance():
    """Advance the state machine: evaluate win/tie, alternate turns, or trigger AI move."""
    # Determine current game status
    winner, start_cell, end_cell = check_winner(state["board"])

    # Handle terminal states
    if winner:
        # Lock game state from receiving further clicks
        state["game_over"] = True
        if winner == 'Tie':
            update_ui_message("It's a Tie!")
        else:
            # Map start and end cells to pixel coordinates and draw winning strike line
            p_start = grid_to_center(start_cell[0], start_cell[1])
            p_end = grid_to_center(end_cell[0], end_cell[1])
            draw_winning_line(p_start, p_end)
            # Announce winner
            winner_name = state["players"][winner]
            update_ui_message(f"🎉 {winner_name} ({winner}) Wins!")
        return

    # Alternate turn between 'X' and 'O'
    state["current_turn"] = 'O' if state["current_turn"] == 'X' else 'X'
    current_name = state["players"][state["current_turn"]]
    update_ui_message(f"Turn: {current_name} ({state['current_turn']})")

    # In PvAI mode, if it is now AI's turn ('O'), schedule AI move
    if state["mode"] == 2 and state["current_turn"] == 'O':
        # Lock user input during AI's turn
        state["lock"] = True
        # Schedule AI response after 400ms delay to simulate natural turn transition
        screen.ontimer(ai_turn, 400)


def handle_click(x, y):
    """Callback triggered by turtle.onscreenclick upon mouse click."""
    # Guard against clicks if game is over or input is currently locked
    if state["game_over"] or state["lock"]:
        return

    # Convert screen coordinates to grid index
    row, col = screen_to_grid(x, y)
    # Ignore clicks outside playable area
    if row is None or col is None:
        return

    # Reject click if target cell is already occupied
    if state["board"][row][col] is not None:
        return

    # Place mark for human player
    place_piece(row, col, state["current_turn"])
    # Evaluate game progress and transition turn
    evaluate_and_advance()

# ==========================================
# 5. AI Decision Engine (AI Layer)
# ==========================================


def ai_turn():
    """
    AI heuristic strategy:
    1. Win: Take any available cell that completes a 3-in-a-row for AI.
    2. Block: Intercept if the opponent has an imminent winning move.
    3. Center: Prioritize taking the center position (1, 1).
    4. Fallback: Select randomly among remaining empty positions.
    """
    # Guard check: release lock and abort if game terminated
    if state["game_over"]:
        state["lock"] = False
        return

    board = state["board"]
    # Collect coordinates of all currently unoccupied cells
    available_moves = [(r, c) for r in range(3)
                       for c in range(3) if board[r][c] is None]

    # Abort if no moves are available
    if not available_moves:
        state["lock"] = False
        return

    target_move = None

    # Strategy 1: Check if AI ('O') can immediately win on this move
    for r, c in available_moves:
        board[r][c] = 'O'            # Simulate move
        w, _, _ = check_winner(board)
        board[r][c] = None           # Revert simulated move
        if w == 'O':
            target_move = (r, c)
            break                    # Winning move found

    # Strategy 2: If no winning move, block opponent ('X') from winning
    if not target_move:
        for r, c in available_moves:
            board[r][c] = 'X'        # Simulate opponent move
            w, _, _ = check_winner(board)
            board[r][c] = None       # Revert simulated move
            if w == 'X':
                target_move = (r, c)
                break                # Blocking move found

    # Strategy 3: Take center square (1, 1) if open
    if not target_move and (1, 1) in available_moves:
        target_move = (1, 1)

    # Strategy 4: Fallback to a random available cell
    if not target_move:
        target_move = random.choice(available_moves)

    # Execute AI move on board
    place_piece(target_move[0], target_move[1], 'O')
    # Release mutex lock to allow player interaction
    state["lock"] = False
    # Evaluate game state after AI move
    evaluate_and_advance()

# ==========================================
# Main Execution Entry Point
# ==========================================


def main():
    # 1. Initialize screen and pens
    init_screen()
    # 2. Open dialog boxes for mode and player names
    setup_game_mode()

    # 3. Draw static grid lines
    draw_grid()
    # 4. Display initial game prompt
    first_player = state["players"]["X"]
    update_ui_message(f"Game Started! Turn: {first_player} (X)")

    # 5. Bind mouse click handler to canvas
    screen.onscreenclick(handle_click)
    # 6. Enter Tkinter event loop to keep the window open and responsive
    screen.mainloop()


# Standard Python script execution check
if __name__ == "__main__":
    main()