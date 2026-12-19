# - Yellow -  Information with a general, but relative importance
# ? Orange -  Examples, abbreviations, acronyms, or explanations
# + Green -  Key words, proper nouns, dates, symbols or mathematical formulas
# ~ Blue -  Definitions of key words, or tabular data
# ! Pink - Important, relative to a test or my career
# * Purple -  Personal interest
# // Gray - Done

"""

Using Python Turtle, build the classic shoot 'em up game - Space Invaders.

"""
#! importing modules to following my CONVENTIONS

import pong         # - for the pong game
import time         # - for time function
import art          # - for ASCII art
import turtle       # - for turtle (the old Tcl/Tk) graphics
import time         # - for time functions
import random       # - for random number generation
import os           # - for OS commands to clear the screen

#! defining local functions

def clear_screen():
    if os.name == 'nt':  # 'nt' stands for Windows
        os.system('cls')
    else:  # For macOS and Linux (posix-based systems)
        os.system('clear')

#// starting with my CONVENTION of introductory information

#// setuping APPLICATION LOGIC "layer" for business logic, routing, templates, etc.

#// setup DATABASE "layer" for business logic, routing, templates, etc.

#// returning to APPLICATION LOGIC for the functions that execute the business logic

#! setting up variables

W = 800
H = 600
C = 20
game_over = False
right_paddle = pong.Paddle((350, 0))
left_paddle = pong.Paddle((-350, 0))
ball = pong.Ball()
scoreboard = pong.Scoreboard()

#! getting started

clear_screen()  # - text based
day = "Day 95 - Space Invaders"
print(art.text2art(day, font='medium'))

#? setting up the screen

screen = turtle.Screen()
screen.setup(width=W, height=H)
screen.bgcolor("black")
screen.title(day)
screen.tracer(0)                                #- turning off the annimation
screen.update()                                 #- update the screen because tracer turned off the animation
screen.listen()

screen.onkey(right_paddle.up, "Up")             #- establishing the controls 
screen.onkey(right_paddle.down, "Down")
screen.onkey(left_paddle.up, "w")
screen.onkey(left_paddle.down, "s")

ball.setheading(random.randint(0, 360))
ball.setheading(10)

ball.goto(0, 0)

while game_over == False:

    # bounce off top and bottom 
    if ball.ycor() >= (H/2) or ball.ycor() <= (-H/2):   
        ball.bounce_wall()
        print("bounce off the wall")

    # bounce off paddle
    if ball.distance(right_paddle) < 50 and ball.xcor() > (H/2-C) or ball.distance(left_paddle) < 50 and ball.xcor() < -(H/2-C):
        ball.bounce_paddle()
        print("bounce off the paddle")

    # miss by player and start moving in the opposite direction
    if ball.xcor() >= (W/2) or ball.xcor() <= (-W/2):
        if ball.xcor() >= (W/2):
            scoreboard.left_score += 1
            scoreboard.board_update()
        elif ball.xcor() <= (-W/2):
            scoreboard.right_score += 1
            scoreboard.board_update()

        ball.goto(0, 0)
        ball.setheading(180 - ball.heading())
        screen.update()
        time.sleep(3)
        print("reset after miss by player")

    ball.move()
    screen.update()
    time.sleep(0.02)

screen.exitonclick()
