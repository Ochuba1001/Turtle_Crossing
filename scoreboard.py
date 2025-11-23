from turtle import Turtle

FONT = ("Courier", 24, "normal")
FONT_2 = ("Courier", 14, "bold")
ALIGNMENT = "center"

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.level = 1
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(-315, 270)
        self.write(f"Level: {self.level}", align=ALIGNMENT, font=FONT_2)

    def increase_level(self):
        self.level += 1
        self.update_scoreboard()

    def start(self):
        self.shape("square")
        self.color("black")
        self.penup()
        self.goto(0,0)
        self.write("Game over", align=ALIGNMENT, font=FONT)
        self.pendown()
