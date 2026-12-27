import turtle

def draw_stone(t, x, y, radius=18):
    """Draw a single stone at (x, y)."""
    t.penup()
    t.goto(x, y - radius)
    t.pendown()
    t.fillcolor("blue")
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

def draw_board(t, stones_left, total_stones, current_player, message=""):
    """Redraw the stones and game information on the screen."""
    t.clear()
    
    # Header display
    t.penup()
    t.goto(0, 220)
    t.color("blue")
    t.write("Nim Game (1 Pile)", align="center")
    
    # Status display
    t.goto(0, 180)
    status_text = "Current Turn: Player " + str(current_player) + " | Stones Left: " + str(stones_left)
    t.write(status_text, align="center")
    
    if message != "":
        t.goto(0, 150)
        t.color("red")
        t.write(message, align="center")
        t.color("blue")

    # Draw stones in a grid/row layout
    stones_per_row = 10
    if stones_left < stones_per_row:
        row_count = stones_left
    else:
        row_count = stones_per_row

    start_x = -((row_count - 1) * 45) / 2
    start_y = 60
    
    for i in range(stones_left):
        row = i // stones_per_row
        col = i % stones_per_row
        x = start_x + (col * 45)
        y = start_y - (row * 45)
        draw_stone(t, x, y)
        
    turtle.update()

def play_nim():
    print("=== Welcome to the Nim Game ===")
    n = int(input("Enter initial number of stones (N): "))
    k = int(input("Enter max stones a player can take per turn (K): "))

    # Turtle screen configuration
    screen = turtle.Screen()
    screen.setup(width=700, height=600)
    screen.title("Nim Game")
    turtle.tracer(0, 0)  # Disable auto-animation for instant rendering

    board_pen = turtle.Turtle()
    board_pen.hideturtle()
    board_pen.speed(0)

    stones_left = n
    current_player = 1

    draw_board(board_pen, stones_left, n, current_player)

    while stones_left > 0:
        if k < stones_left:
            max_take = k
        else:
            max_take = stones_left

        print("\n--- Player " + str(current_player) + "'s Turn ---")
        print("Stones remaining: " + str(stones_left))

        move = int(input("Player " + str(current_player) + ", choose stones to remove (1 to " + str(max_take) + "): "))
        while move < 1 or move > max_take:
            print("Invalid move! You must take between 1 and " + str(max_take) + " stones.")
            move = int(input("Player " + str(current_player) + ", choose stones to remove (1 to " + str(max_take) + "): "))

        stones_left = stones_left - move

        if stones_left == 0:
            # Under Misère rules, taking the last stone causes a loss
            if current_player == 1:
                winner = 2
            else:
                winner = 1

            print("\nPlayer " + str(current_player) + " took the last stone!")
            print("Game Over! Player " + str(winner) + " wins!")
            
            # Final announcement on turtle screen
            board_pen.clear()
            board_pen.penup()
            board_pen.goto(0, 40)
            board_pen.color("blue")
            board_pen.write("Player " + str(winner) + " Wins!")
            board_pen.goto(0, -10)
            board_pen.color("red")
            board_pen.write("Player " + str(current_player) + " took the last stone.")
            turtle.update()
            break

        # Switch players
        if current_player == 1:
            current_player = 2
        else:
            current_player = 1

        draw_board(board_pen, stones_left, n, current_player)

    print("\nClick the game window or close it to exit.")
    screen.exitonclick()

play_nim()