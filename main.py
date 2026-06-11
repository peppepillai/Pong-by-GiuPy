from turtle import Screen
import time
from ball import Ball
from score import Scoreboard
from tiles import FirstTile,SecondTile
from tile import Tile


screen = Screen()
screen.title("Pong")
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.delay(0)


first_tile = Tile(screen,260)
second_tile = Tile(screen,-260)
ball = Ball()
score = Scoreboard()




screen.listen()


#player 1
screen.onkeypress(first_tile.start_moveup, "Up")     # quando premi
screen.onkeyrelease(first_tile.stop_moveup, "Up")    # quando rilasci
screen.onkeypress(first_tile.start_movedown, "Down")     # quando premi
screen.onkeyrelease(first_tile.stop_movedown, "Down")

#player 2
screen.onkeypress(second_tile.start_moveup, "w")     # quando premi
screen.onkeyrelease(second_tile.stop_moveup, "w")    # quando rilasci
screen.onkeypress(second_tile.start_movedown, "s")     # quando premi
screen.onkeyrelease(second_tile.stop_movedown, "s")



game_on = True
while game_on:

    time.sleep(0.025)
    screen.update()
    ball.move()
    score.increase(ball)

    if ball.detect_wall_collision():
        ball.wall_collide()

    for tile in (first_tile, second_tile):
        if ball.detect_tile_collision(tile):
            ball.tile_collide(tile)


    if ball.detect_point_first_tile(first_tile):
        ball.reset_ball()
        score.increase(ball)

    elif ball.detect_point_second_tile(second_tile):
        ball.reset_ball()
        score.increase(ball)





screen.exitonclick()



