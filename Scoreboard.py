from turtle import Turtle
ALIGNMENT = "center"
FONT=("Courier", 24, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        with open("data.txt","r") as file:
         self.high_score = int(file.read())
        self.score = 0
        self.color("white")
        self.penup()
        self.goto(0,270)
        self.update_score()
        self.hideturtle()

    def update_score(self):
        self.clear()
        self.write(f"Score: {self.score} High Score:{self.high_score}", align=ALIGNMENT, font=FONT)


    def increase_score(self):
        self.score += 1
        self.update_score()

    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write("GAME OVER", align="center", font=("Courier", 24, "normal"))

    def add_highscore(self):

        if self.score>self.high_score:
            self.high_score = self.score

            with open("data.txt", "w") as file:
             file.write(f"{self.high_score}")
        self.score = 0
        self.update_score()

