from turtle import Screen, Turtle

from paddle import Paddle

import time

from ball import Ball

from scoreboard import Scoreboard

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong Comeback")
screen.tracer(0)

l_paddle = Paddle(-350)
r_paddle = Paddle(350)
ball = Ball()
scoreboard = Scoreboard()


screen.listen()
screen.onkey(r_paddle.up,"Up")
screen.onkey(r_paddle.down,"Down")
screen.onkey(l_paddle.up,"w")
screen.onkey(l_paddle.down,"s")


game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    #detect collision with wall
    if ball.ycor() >= 280 or ball.ycor() <= -280:
        #needs to bounce
        ball.bounce_y()


    #detect collision with paddle
    if ball.distance(r_paddle) <50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()



    #detect out of bounds

    #r_paddle
    if ball.xcor() > 380 and ball.distance(l_paddle) > 50:
        scoreboard.r_point()

        ball.setback_reset()

    if ball.xcor() < -380 and ball.distance(r_paddle) > 50:
        scoreboard.l_point()

        ball.setback_reset()




screen.exitonclick()
