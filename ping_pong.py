
import turtle
import time
import tkinter as tk
import random

#screen
sc = turtle.Screen()
sc.title("Ping Pong")
sc.bgcolor("black")
sc.setup(width=1000, height=600)
sc.tracer(0)

#player 1
left_pad = turtle.Turtle()
left_pad.speed(0)
left_pad.shape("square")
left_pad.color("white")
left_pad.shapesize(stretch_wid=6, stretch_len=2)
left_pad.penup()
left_pad.goto(-400, 0)

#player 2
right_pad = turtle.Turtle()
right_pad.speed(0)
right_pad.shape("square")
right_pad.color("white")
right_pad.shapesize(stretch_wid=6, stretch_len=2)
right_pad.penup()
right_pad.goto(400, 0)

#store balls 
balls = []

#new ball
def create_ball():
    hit_ball = turtle.Turtle()
    hit_ball.speed(0)
    hit_ball.shape("circle")
    hit_ball.color(random.choice(["orange", "red", "yellow", "magenta"]))
    hit_ball.penup()
    hit_ball.goto(0, 0)

    hit_ball.dx = random.choice([-3, 3])
    hit_ball.dy = random.choice([-3, 3])

    balls.append(hit_ball)


#add more ball
def add_more_ball():
    create_ball()


#initialise ball
create_ball()

#initialise score 
left_player = 0
right_player = 0

#score display 
sketch = turtle.Turtle()
sketch.speed(0)
sketch.color("pink")
sketch.penup()
sketch.hideturtle()
sketch.goto(0, 260)
sketch.write("Player 1 (L): 0    Player 2 (R): 0",
             align="center", font=("Courier", 20, "normal"))


#racket movement
paddle_speed = 5

keys = {
    "w": False,
    "s": False,
    "Up": False,
    "Down": False
}

def key_down(key):
    keys[key] = True

def key_up(key):
    keys[key] = False


#keyboard
sc.listen()

sc.onkeypress(lambda: key_down("w"), "w")
sc.onkeyrelease(lambda: key_up("w"), "w")

sc.onkeypress(lambda: key_down("s"), "s")
sc.onkeyrelease(lambda: key_up("s"), "s")

sc.onkeypress(lambda: key_down("Up"), "Up")
sc.onkeyrelease(lambda: key_up("Up"), "Up")

sc.onkeypress(lambda: key_down("Down"), "Down")
sc.onkeyrelease(lambda: key_up("Down"), "Down")



def move_paddles():

    if keys["w"] and left_pad.ycor() < 240:
        left_pad.sety(left_pad.ycor() + paddle_speed)

    if keys["s"] and left_pad.ycor() > -240:
        left_pad.sety(left_pad.ycor() - paddle_speed)

    if keys["Up"] and right_pad.ycor() < 240:
        right_pad.sety(right_pad.ycor() + paddle_speed)

    if keys["Down"] and right_pad.ycor() > -240:
        right_pad.sety(right_pad.ycor() - paddle_speed)


#add more balls (button)
root = sc.getcanvas().winfo_toplevel()

add_button = tk.Button(
    root,
    text="ADD MORE BALLS",
    font=("Arial", 12, "bold"),
    bg="blue",
    fg="white",
    command=add_more_ball
)

add_button.place(x=430, y=550)


#main game 
while True:
    move_paddles()

    sc.update()
    time.sleep(0.005)

    
    for hit_ball in balls:

        hit_ball.setx(hit_ball.xcor() + hit_ball.dx)
        hit_ball.sety(hit_ball.ycor() + hit_ball.dy)

        #check top and bottom boundaries
        if hit_ball.ycor() > 280:
            hit_ball.sety(280)
            hit_ball.dy *= -1

        if hit_ball.ycor() < -280:
            hit_ball.sety(-280)
            hit_ball.dy *= -1

        #right edge for player 1
        if hit_ball.xcor() > 500:
            hit_ball.goto(0, 0)
            hit_ball.dy *= -1

            left_player += 1
            sketch.clear()
            sketch.write(
                "Player 1 (L): {}    Player 2 (R): {}".format(
                    left_player, right_player),
                align="center",
                font=("Courier", 20, "normal")
            )

        #left edge for player 2 
        if hit_ball.xcor() < -500:
            hit_ball.goto(0, 0)
            hit_ball.dy *= -1

            right_player += 1
            sketch.clear()
            sketch.write(
                "Player 1 (L): {}    Player 2 (R): {}".format(
                    left_player, right_player),
                align="center",
                font=("Courier", 20, "normal")
            )

        # right collision
        if (hit_ball.dx > 0 and
            360 < hit_ball.xcor() < 380 and
            right_pad.ycor() - 60 < hit_ball.ycor() <
            right_pad.ycor() + 60):

            hit_ball.setx(360)
            hit_ball.dx *= -1

        #left collision
        if (hit_ball.dx < 0 and
            -380 < hit_ball.xcor() < -360 and
            left_pad.ycor() - 60 < hit_ball.ycor() <
            left_pad.ycor() + 60):

            hit_ball.setx(-360)
            hit_ball.dx *= -1

