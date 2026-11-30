
from turtle import Screen, Turtle
from tkinter import simpledialog, messagebox

from snake_game import play_snake
from pong_game import play_pong
from turtle_crossing import play_turtle_crossing

from database import get_high_score, get_leaderboard


# ---------------- SCREEN SETUP ----------------

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("#101827")
screen.title("Python Arcade")
screen.tracer(0)

menu_items = []
button_actions = []


# ---------------- CLEAR MENU ----------------

def clear_menu():

    screen.onclick(None)

    for item in menu_items:
        item.clear()
        item.hideturtle()

    menu_items.clear()


# ---------------- DRAW TEXT ----------------

def draw_text(text, x, y, size, color="white"):

    writer = Turtle()
    writer.hideturtle()
    writer.penup()
    writer.speed(0)
    writer.color(color)
    writer.goto(x, y)

    writer.write(
        text,
        align="center",
        font=("Arial", size, "bold")
    )

    menu_items.append(writer)


# ---------------- CREATE BUTTON ----------------

def create_button(label, color, y_position, action):

    button = Turtle()
    button.hideturtle()
    button.penup()
    button.speed(0)

    # Draw rectangle
    button.goto(-100, y_position - 16)
    button.color(color)

    button.begin_fill()

    for _ in range(2):
        button.forward(200)
        button.left(90)
        button.forward(32)
        button.left(90)

    button.end_fill()

    # Add button text
    button.goto(0, y_position - 9)
    button.color("white")

    button.write(
        label,
        align="center",
        font=("Arial", 14, "bold")
    )

    menu_items.append(button)

    # Store button action
    button_actions.append((y_position, action))


# ---------------- HANDLE MOUSE CLICK ----------------

def handle_menu_click(x, y):

    for button_y, action in button_actions:

        if button_y - 16 <= y <= button_y + 16:

            if -100 <= x <= 100:
                action(x, y)
                return


# ---------------- MAIN MENU ----------------

def show_menu():

    clear_menu()
    button_actions.clear()

    screen.bgcolor("#101827")

    draw_text("PYTHON ARCADE", 0, 210, 30)
    draw_text("CHOOSE YOUR GAME", 0, 165, 13, "lightgray")

    # Game buttons
    create_button(
        "SNAKE GAME",
        "green",
        100,
        lambda x, y: select_game("snake")
    )

    create_button(
        "PONG GAME",
        "blue",
        25,
        lambda x, y: select_game("pong")
    )

    create_button(
        "TURTLE CROSSING",
        "orange",
        -50,
        lambda x, y: select_game("turtle")
    )

    create_button(
        "LEADERBOARD",
        "purple",
        -125,
        lambda x, y: show_leaderboard()
    )

    draw_text("CLICK TO PLAY", 0, -210, 12, "lightgray")

    screen.update()

    # Enable mouse clicks
    screen.onclick(handle_menu_click)


# ---------------- SELECT GAME ----------------

def select_game(game):

    # Ask for username
    username = simpledialog.askstring(
        "Player Login",
        "Enter your username:"
    )

    if username is None or not username.strip():
        screen.listen()
        return

    username = username.strip()

    clear_menu()

    screen.bgcolor("black")
    screen.update()

    # Get personal highest score
    high_score = get_high_score(username, game)

    # Start selected game
    if game == "snake":

        play_snake(screen, username, high_score)

    elif game == "pong":

        play_pong(screen, username, high_score)

    elif game == "turtle":

        play_turtle_crossing(screen, username, high_score)

    # Return to main menu
    show_menu()


# ---------------- LEADERBOARD ----------------

def show_leaderboard():

    game = simpledialog.askstring(
        "Leaderboard",
        "Enter game: snake / pong / turtle"
    )

    if not game:
        screen.listen()
        return

    game = game.lower().strip()

    if game not in ["snake", "pong", "turtle"]:

        messagebox.showerror(
            "Invalid Game",
            "Enter snake, pong or turtle."
        )

        screen.listen()
        return

    records = get_leaderboard(game)

    result = f"TOP 5 PLAYERS - {game.upper()}\n\n"

    if not records:

        result += "No scores available yet."

    else:

        for i, (name, score) in enumerate(records, start=1):

            result += f"{i}. {name} - {score}\n"

    messagebox.showinfo("Leaderboard", result)

    screen.listen()


# ---------------- START APPLICATION ----------------

show_menu()

screen.mainloop()
