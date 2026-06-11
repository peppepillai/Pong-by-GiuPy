from turtle import Turtle




class FirstTile(Turtle):
    def __init__(self,screen):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.shapesize(4, 0.8)
        self.penup()
        self.goto(260, 0)
        self.screen = screen
        self.movingup = False
        self.movingdown = False
        self.score = 0
        self.update()

    def start_moveup(self):
        self.movingup = True

    def stop_moveup(self):
        self.movingup = False

    def start_movedown(self):
        self.movingdown = True

    def stop_movedown(self):
        self.movingdown = False

    def update(self):

        if self.movingup:
            self.sety(self.ycor() + 8)
        if self.movingdown:
            self.sety(self.ycor() - 8)

        self.screen.update()
        self.screen.ontimer(self.update, 20)



class SecondTile(FirstTile):
    def __init__(self, screen):
        super().__init__(screen)
        self.goto(-260, 0)

