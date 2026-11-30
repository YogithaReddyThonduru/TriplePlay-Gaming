
from turtle import Turtle
import random
import time

from scoreboard import Scoreboard
from database import save_score


def play_turtle_crossing(screen, username, high_score):

    # Create player turtle
    player = Turtle("turtle")
    player.color("green")
    player.penup()
    player.setheading(90)
    player.goto(0, -270)

    # Create cars
    cars = []

    for _ in range(10):
        car = Turtle("square")
        car.penup()
        car.shapesize(stretch_wid=1, stretch_len=2)
        car.color(random.choice(["red", "blue", "yellow", "orange"]))
        car.goto(random.randint(-280, 280), random.randint(-200, 250))
        cars.append(car)

    # Scoreboard
    scoreboard = Scoreboard(username, "turtle", high_score)

    # Player movement
    def move_up():
        player.forward(20)

    screen.listen()
    screen.onkey(move_up, "Up")

    game_on = True
    car_speed = 2

    while game_on:

        screen.update()
        time.sleep(0.02)

        # Move cars
        for car in cars:
            car.setx(car.xcor() - car_speed)

            if car.xcor() < -320:
                car.goto(random.randint(300, 500),
                         random.randint(-200, 250))

            # Collision detection
            if player.distance(car) < 25:
                game_on = False

        # Reach finish line
        if player.ycor() > 280:

            player.goto(0, -270)

            scoreboard.increase_score()

            car_speed += 0.5

    # Save score
    save_score(username, "turtle", scoreboard.get_score())

    scoreboard.game_over()
    screen.update()
    time.sleep(2)

    # Clear objects
    player.hideturtle()

    for car in cars:
        car.hideturtle()

    scoreboard.clear()
    scoreboard.hideturtle()
