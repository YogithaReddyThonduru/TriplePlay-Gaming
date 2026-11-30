
from turtle import Turtle
import random
import time

from scoreboard import Scoreboard
from database import save_score


def play_snake(screen, username, high_score):

    # Create snake
    segments = []

    for position in [(0, 0), (-20, 0), (-40, 0)]:
        segment = Turtle("square")
        segment.color("white")
        segment.penup()
        segment.goto(position)
        segments.append(segment)

    # Create food
    food = Turtle("circle")
    food.color("red")
    food.penup()
    food.shapesize(0.5, 0.5)

    def move_food():
        x = random.randrange(-260, 261, 20)
        y = random.randrange(-260, 261, 20)
        food.goto(x, y)

    move_food()

    # Create scoreboard
    scoreboard = Scoreboard(username, "snake", high_score)

    # Movement functions
    def up():
        if segments[0].heading() != 270:
            segments[0].setheading(90)

    def down():
        if segments[0].heading() != 90:
            segments[0].setheading(270)

    def left():
        if segments[0].heading() != 0:
            segments[0].setheading(180)

    def right():
        if segments[0].heading() != 180:
            segments[0].setheading(0)

    screen.listen()
    screen.onkey(up, "Up")
    screen.onkey(down, "Down")
    screen.onkey(left, "Left")
    screen.onkey(right, "Right")

    # Game loop
    game_on = True

    while game_on:

        screen.update()
        time.sleep(0.1)

        # Move body segments
        for i in range(len(segments) - 1, 0, -1):
            segments[i].goto(segments[i - 1].position())

        segments[0].forward(20)

        # Food collision
        if segments[0].distance(food) < 15:

            move_food()

            new_segment = Turtle("square")
            new_segment.color("white")
            new_segment.penup()
            new_segment.goto(segments[-1].position())
            segments.append(new_segment)

            scoreboard.increase_score()

        # Wall collision
        head = segments[0]

        if (head.xcor() > 280 or head.xcor() < -280 or
                head.ycor() > 280 or head.ycor() < -280):
            game_on = False

        # Body collision
        for segment in segments[1:]:
            if head.distance(segment) < 10:
                game_on = False

    # Game over
    save_score(username, "snake", scoreboard.get_score())

    scoreboard.game_over()

    screen.update()

    time.sleep(2)

    # Clear game objects
    for segment in segments:
        segment.hideturtle()

    food.hideturtle()
    scoreboard.clear()
    scoreboard.hideturtle()
