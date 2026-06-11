from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.scoreleft = 0
        self.scoreright = 0
        self.speed = 0.20
        self.penup()
        self.hideturtle()
        self.pencolor("white")
        self.update_score()



    def update_score(self):
        self.clear()
        self.draw_net()

        self.goto(-150, 230)
        self.write(f"{self.scoreleft}", align="center", font=("Arial", 40, "normal"))
        self.goto(150, 230)
        self.write(f"{self.scoreright}", align="center", font=("Arial", 40, "normal"))

    def increase(self,ball):
        if ball.xcor() < -268:
            self.scoreright += 1
            self.update_score()
        elif ball.xcor() > 268:
            self.scoreleft += 1
            self.update_score()

    def draw_net(self):
        self.goto(0, 300)
        self.setheading(270)

        for _ in range(30):
            self.pendown()
            self.forward(10)
            self.penup()
            self.forward(10)