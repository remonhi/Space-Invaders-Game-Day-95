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

import time         # - for time function
import art          # - for ASCII art
import turtle       # - for turtle (the old Tcl/Tk) graphics
import random       # - for random number generation
import os           # - for OS commands to clear the screen

#! defining local functions

def clear_screen():
    if os.name == 'nt':  # 'nt' stands for Windows
        os.system('cls')
    else:  # For macOS and Linux (posix-based systems)
        os.system('clear')

def update_game():

    global invader_moves, next_shot, formation_direction, victory 
    
    alive_invaders = []     

    alldestroyed = True        

    for invader in invaders:                                #* making the formatation move 
        if invader.isalive:
            alive_invaders.append(invader)

    if alive_invaders:

        boundary_hit = False

        for invader in alive_invaders:
            new_x = invader.xcor() + formation_speed * formation_direction

            if abs(new_x) >= WIDTH / 2 - 30:
                boundary_hit = True
                break

        if boundary_hit:
            formation_direction *= -1

            for invader in alive_invaders:
                invader.sety(invader.ycor() - formation_drop)

        else:
            for invader in alive_invaders:
                invader.setx(
                    invader.xcor() + formation_speed * formation_direction
                )


    for invader, laser in zip(invaders, invader_lasers):         #* managing the lasers 
        if invader.isalive:
            invader.shoot_counter += 1
            if invader.shoot_counter >= invader.next_shot:
                laser.shoot(invader)
                if laser.isshooting:
                    invader.shoot_counter = 0
                    invader.next_shot = random.randint(257, 541)

    for laser in invader_lasers:
        laser.move()

    cannon_laser.move()                                         #* moving the cannon

    for laser in [cannon_laser] + invader_lasers:               #* barrier taking a hit from cannon or invader  
        if laser.isshooting:
            for barricade in barricades:
                if barricade.damagestatus > 0:
                    if laser.distance(barricade) < 35:
                        barricade.gothit()
                        if barricade.damagestatus == 0:
                            gamestatus.updatestatus("BARRICADE DESTROYED!")
                        laser.hideturtle()
                        laser.isshooting = False
                        break

    for invader in invaders:                                    #* check whether all invaders have been destroyed
        if invader.isalive:
            alldestroyed = False
            break



    if cannon_laser.isshooting:                                 #* detecting hit to invader 
        for invader in alive_invaders:
            if cannon_laser.distance(invader) < 25:
                gamestatus.updatestatus("INVADER HIT!")
                cannon_laser.hideturtle()
                cannon_laser.isshooting = False
                invader.gothit()
                score.updatepoints(10)
                break

    for laser in invader_lasers:                                 #* detecting hit to cannon 
        if laser.isshooting and not cannon.gothit:         
            if laser.distance(cannon) < 25:
                laser.hideturtle()
                laser.isshooting = False

                cannon.lostlife()
                gamestatus.updatestatus("CANNON HIT!")
                score.updatelives()
                break 

    #if alldestroyed and score.lives > 0:    #! TESTING NOW WITH UNLIMITED LIVES, BUT NEED TO CHANGE LATER 
    if alldestroyed:
        gamestatus.updatestatus("INVASION STOPPED!")
        victory = True 

    for invader in alive_invaders:                             #* position overrun and all is lost
        if invader.isalive and invader.ycor() <= cannon.ycor() + 40:
            score.lives = 0
            score.updatedisplay()
            gamestatus.updatestatus("POSITION OVERRUN!")
            break



    screen.update()
    screen.ontimer(update_game, 16)

#! setting up variables

BASE = 20
WIDTH     = 800
HEIGHT = 600
RIGHT = 0
UP = 90
LEFT = 180
DOWN = 270
ROWS = 3
COLUMNS = 5
ROWSPACE = 70
COLUMNSPACE = 40

invader_moves = 0
next_shot = random.randint(257, 541)
barricades = []
invaders = []
invader_lasers = []
formation_direction = 1
formation_speed = 2
formation_drop = BASE
victory = False 



turtle_colors = [
    "red", "green", "blue", "yellow", "orange", "purple", "pink", "cyan",
    "magenta", "brown", "black", "white", "gray", "gold", "silver",
    "darkblue", "lightgreen", "tomato", "lavender", "peachpuff",
    "deepskyblue", "forestgreen", "lightsalmon"
]



class SpaceInvader(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("green")
        self.penup()
        self.speed("fastest")
        self.shapesize(1, 2)
        self.drop_distance = BASE 
        self.isalive = True 
        self.shoot_counter = 0
        self.next_shot = random.randint(257, 541)

        #? making it move 
        self.move_speed = 7
        self.direction = 1

    def move(self):
        new_x = self.xcor() + (self.move_speed * self.direction)

        if abs(new_x) >= (WIDTH / 2 - 30):
            self.direction *= -1
            self.sety(self.ycor() - self.drop_distance)
        else:
            self.setx(new_x)


    def gothit(self):
        self.isalive = False
        self.color("red")
        screen.ontimer(self.hideturtle, 300)


class LaserCannon(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("triangle")
        self.color("white")
        self.penup()
        self.speed("fastest")
        self.setheading(UP)
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.move_speed = 15
        self.gothit = False 

    def moveleft(self):
        new_x = self.xcor() - self.move_speed
        if new_x >= -(WIDTH / 2 - 30):
            self.setx(new_x)

    def moveright(self):
        new_x = self.xcor() + self.move_speed
        if new_x <= (WIDTH / 2 - 30):
            self.setx(new_x)

    def lostlife(self):
        if not self.gothit:
            self.gothit = True
            self.color("red")
            screen.ontimer(self.recover, 300)

    def recover(self):
        self.color("white")
        self.gothit = False


class Barricade(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("blue")
        self.penup()
        self.speed("fastest")
        self.shapesize(1, 3)
        self.damagestatus = 4


    def gothit(self):
            if self.damagestatus > 0: 
                self.damagestatus -= 1
                if self.damagestatus == 3: self.color("cyan")
                elif self.damagestatus == 2: self.color("orange")
                elif self.damagestatus == 1: self.color("red")
                elif self.damagestatus == 0: self.hideturtle()
                                             
class LaserShot(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("yellow")
        self.penup()
        self.speed("fastest")
        self.shapesize(stretch_wid=0.5, stretch_len=0.2)
        self.hideturtle()

        self.move_speed = 10
        self.direction = 1
        self.isshooting = False

    def shoot(self, shooter):
        if not self.isshooting:
            self.goto(
                shooter.xcor(),
                shooter.ycor() + (20 * self.direction)
            )
            self.showturtle()
            self.isshooting = True

    def move(self):
        if self.isshooting:
            self.sety(
                self.ycor() + (self.move_speed * self.direction)
            )

            if abs(self.ycor()) > HEIGHT / 2:
                self.hideturtle()
                self.isshooting = False



class ScoreBoard(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("white")
        self.score = 0
        self.lives = 3

        self.goto(0, 260)
        self.updatedisplay()

    def updatedisplay(self):
        self.clear()
        self.write(
            f"Score: {self.score}    Lives: {self.lives}",
            align="center",
            font=("Arial", 16, "normal")
        )

    def updatepoints(self, points):
        self.score += points
        self.updatedisplay()

    def updatelives(self):
        if self.lives > 0:
            self.lives -= 1
            self.updatedisplay()


class StatusMessage(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("yellow")
        self.goto(0, 230)

    def updatestatus(self, message):
        self.clear()
        self.write(
            message,
            align="center",
            font=("Arial", 14, "bold")
        )

        screen.ontimer(self.hidestatus, 1000)


    def hidestatus(self):
            self.clear()

#! getting started

clear_screen()  # - text based
day = "Day 95 - Space Invaders"
print(art.text2art(day, font='medium'))

#! configuring the game environment

screen = turtle.Screen()                                #- create the Turtle screen
print(screen.getshapes())                               #- just a rabbit hole 
screen.setup(width=WIDTH, height=HEIGHT)                #- size of the visible window 
screen.screensize(                                      #- size of drawing canvas 
        canvwidth=WIDTH-20,
        canvheight=HEIGHT-20
        )
screen.getcanvas().update_idletasks()                   #- to update Tkinter before continuing 
screen.bgcolor("black")                                 #- set the background color to black
screen.title(day)                                       #- set the window title
screen.tracer(0)                                        #- disable automatic animation

for row in range(ROWS):                                 # - Create invader formation
    for col in range(COLUMNS):
        invader = SpaceInvader()
        x = (col - (COLUMNS - 1) / 2) * ROWSPACE
        y = 200 - row * COLUMNSPACE
        invader.goto(x, y)
        invaders.append(invader)

        invader_laser = LaserShot()
        invader_laser.color("red")
        invader_laser.direction = -1
        invader_lasers.append(invader_laser)



cannon = LaserCannon()
cannon.goto(0, -250)

cannon_laser = LaserShot()
cannon_laser.goto(0, -220)

positions = [
    (-WIDTH/2+BASE*5,-180),
    (0,-180),
    (WIDTH/2-BASE*5,-180),
]

for position in positions:
    barricade = Barricade()
    barricade.goto(position)
    barricades.append(barricade)



score = ScoreBoard()
gamestatus = StatusMessage()

screen.update()                                         #- manually refresh the screen
screen.listen()                                         #- enable keyboard event listening
screen.onkey(cannon.moveleft, "Left")
screen.onkey(cannon.moveright, "Right")
screen.onkey(lambda: cannon_laser.shoot(cannon), "space")
update_game()
screen.mainloop()


