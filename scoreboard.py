
from turtle import Turtle


class Scoreboard(Turtle):

    def __init__(self, username, game, high_score):
        super().__init__()

        self.username = username
        self.game = game
        self.score = 0
        self.high_score = high_score

        self.color("white")
        self.penup()
        self.hideturtle()

        self.goto(0, 260)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()

        self.write(
            f"{self.username} | Score: {self.score} | Best: {self.high_score}",
            align="center",
            font=("Arial", 14, "bold")
        )

    def increase_score(self, points=1):
        self.score += points

        if self.score > self.high_score:
            self.high_score = self.score

        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)

        self.write(
            f"GAME OVER\nFinal Score: {self.score}",
            align="center",
            font=("Arial", 22, "bold")
        )

    def get_score(self):
        return self.score
