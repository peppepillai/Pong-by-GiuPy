from turtle import Turtle
import random


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.shapesize(0.3, 0.3)
        self.dx = random.choice([-4, 4])
        self.dy = random.choice([-2, 2])

    def reset_ball(self):
        self.goto(0,0)



    def move(self):
        new_x = self.xcor() + self.dx
        new_y = self.ycor() + self.dy
        self.goto(new_x, new_y)

    def wall_collide(self):
        self.dx = self.dx
        self.dy = -self.dy

    def detect_wall_collision(self):
        if self.ycor() < -290 or self.ycor() > 290:
            return True
        return False

    def detect_angle_collision(self, tile):
        offset = self.ycor() - tile.ycor()
        return offset


    # def detect_tile_collision(self, tile):
    #     if self.xcor() < -250 or self.xcor() > 250:
    #         if tile.ycor() - 40 < self.ycor() < tile.ycor() + 40:
    #             return True
    #     return False
    def detect_tile_collision(self, tile):
        if abs(self.xcor() - tile.xcor()) < 20 and abs(self.ycor() - tile.ycor()) < 40:
            return True
        return False


    def tile_collide(self,tile):
        self.dx = -self.dx
        offset = self.detect_angle_collision(tile)/40
        print(offset)
        if offset > 0.3:
            zone = 1
        elif offset < -0.3:
            zone = -1
        else:
            zone = 0
        match zone:
            case 0:
                self.dy = random.choice([-1, 1])
                print(self.dy)
                print("centro")
            case -1:
                self.dy = random.choice([-2, -3])
                print(self.dy)
                print("sotto")
            case 1:
                self.dy = random.choice([2,3])
                print(self.dy)
                print("sopra")

    def detect_point_first_tile(self,tile):
        if self.xcor() > 268:
            if not self.detect_tile_collision(tile):
                return True
        return False

    def detect_point_second_tile(self, tile):
        if self.xcor() <-268:
            if not self.detect_tile_collision(tile):
                return True
        return False