# Breakout Game

import turtle
import tkinter
import time
from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
from block import Blocks
from scoreboard import Score

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=500)
screen.title("Breakout")
screen.tracer(0)

paddle = Paddle()
ball = Ball()
block = Blocks()
block.create_blocks()
score = Score()
score.update_scoreboard()

screen.listen()
screen.onkey(paddle.go_left, "Left")
screen.onkey(paddle.go_right, "Right")

try:
    game_is_on = True
    while game_is_on:

        time.sleep(0.03)
        screen.update()
        ball.move()

        if ball.ycor() > 230:
            ball.bounce_y()

        if ball.xcor() > 370 or ball.xcor() < -370:
            ball.bounce_x()

        if ball.y_move < 0 and -210 < ball.ycor() < -190:
            if paddle.xcor() - 100 < ball.xcor() < paddle.xcor() + 100:
                offset = ball.xcor() - paddle.xcor()
                ball.set_direction(offset)

        if ball.ycor() < -230:
            ball.reset_position()
            score.hearts -= 1
            paddle.goto(0, -200)
            score.update_scoreboard()
            if score.hearts <= 0:
                game_is_on = False
                break

        for b in block.blocks[:]:
            if b.distance(ball) < 30:
                ball.bounce_y()
                b.hideturtle()
                block.blocks.remove(b)
                score.score += 10
                score.update_scoreboard()
            if len(block.blocks) == 0:
                score.you_win()
                game_is_on = False
                exit(0)

    score.game_over()
    screen.exitonclick()

except (turtle.Terminator, tkinter.TclError):
    print("Turtle graphics window closed.")
