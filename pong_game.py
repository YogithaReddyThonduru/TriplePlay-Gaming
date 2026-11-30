
from turtle import Turtle
import time

from database import save_score


def play_pong(screen, username, high_score):

    # ---------------- PADDLES ----------------

    left_paddle = Turtle()
    left_paddle.shape("square")
    left_paddle.color("white")
    left_paddle.shapesize(stretch_wid=5, stretch_len=1)
    left_paddle.penup()
    left_paddle.goto(-270, 0)

    right_paddle = Turtle()
    right_paddle.shape("square")
    right_paddle.color("white")
    right_paddle.shapesize(stretch_wid=5, stretch_len=1)
    right_paddle.penup()
    right_paddle.goto(270, 0)

    # ---------------- BALL ----------------

    ball = Turtle()
    ball.shape("circle")
    ball.color("yellow")
    ball.penup()

    ball_x = 4
    ball_y = 3

    # ---------------- SCORES ----------------

    player1_score = 0
    player2_score = 0

    scoreboard = Turtle()
    scoreboard.hideturtle()
    scoreboard.color("white")
    scoreboard.penup()
    scoreboard.goto(0, 250)

    game_message = Turtle()
    game_message.hideturtle()
    game_message.color("white")
    game_message.penup()

    def update_score():

        scoreboard.clear()

        scoreboard.write(
            f"{username}: {player1_score}     Player 2: {player2_score}     Best: {high_score}",
            align="center",
            font=("Arial", 13, "bold")
        )

    update_score()

    # ---------------- PADDLE CONTROLS ----------------

    def left_up():
        if left_paddle.ycor() < 220:
            left_paddle.sety(left_paddle.ycor() + 35)

    def left_down():
        if left_paddle.ycor() > -220:
            left_paddle.sety(left_paddle.ycor() - 35)

    def right_up():
        if right_paddle.ycor() < 220:
            right_paddle.sety(right_paddle.ycor() + 35)

    def right_down():
        if right_paddle.ycor() > -220:
            right_paddle.sety(right_paddle.ycor() - 35)

    screen.listen()

    # Player 1: W and S
    screen.onkey(left_up, "w")
    screen.onkey(left_down, "s")
    screen.onkey(left_up, "W")
    screen.onkey(left_down, "S")

    # Player 2: Arrow keys
    screen.onkey(right_up, "Up")
    screen.onkey(right_down, "Down")

    # ---------------- GAME LOOP ----------------

    game_on = True

    while game_on:

        screen.update()
        time.sleep(0.015)

        # Move ball
        ball.setx(ball.xcor() + ball_x)
        ball.sety(ball.ycor() + ball_y)

        # Top and bottom wall collision
        if ball.ycor() > 280 or ball.ycor() < -280:
            ball_y *= -1

        # Right paddle collision
        if (ball.distance(right_paddle) < 55
                and ball.xcor() > 245
                and ball_x > 0):

            ball_x *= -1

        # Left paddle collision
        if (ball.distance(left_paddle) < 55
                and ball.xcor() < -245
                and ball_x < 0):

            ball_x *= -1

        # Right player misses
        if ball.xcor() > 290:

            player1_score += 1
            ball.goto(0, 0)

            ball_x = -4
            ball_y = 3

            update_score()

        # Left player misses
        if ball.xcor() < -290:

            player2_score += 1
            ball.goto(0, 0)

            ball_x = 4
            ball_y = 3

            update_score()

        # Winning condition
        if player1_score >= 5 or player2_score >= 5:
            game_on = False

    # ---------------- GAME OVER ----------------

    save_score(username, "pong", player1_score)

    game_message.goto(0, 30)

    if player1_score > player2_score:
        result = f"{username} WINS!"

    else:
        result = "PLAYER 2 WINS!"

    game_message.write(
        f"GAME OVER\n{result}\n{player1_score} - {player2_score}",
        align="center",
        font=("Arial", 22, "bold")
    )

    screen.update()
    time.sleep(3)

    # ---------------- CLEANUP ----------------

    left_paddle.hideturtle()
    right_paddle.hideturtle()
    ball.hideturtle()
    scoreboard.clear()
    game_message.clear()
