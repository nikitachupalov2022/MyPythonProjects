# Python ping pong game
import turtle
import time
import random
import math


# Functions

def move_padel_1():
    if padel_1.direction == "up":
        padel_1.sety(padel_1.ycor() + 15)
    elif padel_1.direction == "down":
        padel_1.sety(padel_1.ycor() - 15)

def move_padel_2():
    if padel_2.direction == "up":
        padel_2.sety(padel_2.ycor() + 15)
    elif padel_2.direction == "down":
        padel_2.sety(padel_2.ycor() - 15)

def move_ball(x, y):
    ball.setx(ball.xcor() + x)
    ball.sety(ball.ycor() + y)

def padel_1_go_up():
    padel_1.direction = "up"
def padel_1_go_down():
    padel_1.direction = "down"
def padel_2_go_up():
    padel_2.direction = "up"
def padel_2_go_down():
    padel_2.direction = "down"

def set_random_ball_speed():
    x = random.choice([-12, -10, -8, -6, 6, 8, 10, 12])
    y_list = [math.sqrt(225 - x ** 2), -math.sqrt(225 - x ** 2)]
    y = random.choice(y_list)
    return x, y

def reset():
    global delay
    ball.goto(0, 0)
    padel_1.goto(-350, 0)
    padel_2.goto(350, 0)
    padel_1.direction = "stop"
    padel_2.direction = "stop"
    time.sleep(1)
    pen.clear()
    pen.write(f"Player 1: {padel_1.score}                 Player 2: {padel_2.score}", align="center",font=("Arial", 24, "normal"))
    ball_rand_values = set_random_ball_speed()
    ball.x = ball_rand_values[0]
    ball.y = ball_rand_values[1]
    delay = 0.1


# Set up the screen

vw = turtle.Screen()
vw.title("2D Ping Pong game")
vw.bgcolor("blue")
vw.setup(width=800, height=800)
vw.tracer(0)
delay = 0.1
i = 0

# Create the first padel

padel_1 = turtle.Turtle()
padel_1.speed(0)
padel_1.shape("square")
padel_1.shapesize(stretch_wid=6, stretch_len=1)
padel_1.color("black")
padel_1.penup()
padel_1.goto(-350, 0)
padel_1.direction = "stop"
padel_1.score = 0

# Create the second padel

padel_2 = turtle.Turtle()
padel_2.speed(0)
padel_2.shape("square")
padel_2.shapesize(stretch_wid=6, stretch_len=1)
padel_2.color("black")
padel_2.penup()
padel_2.goto(350, 0)
padel_2.direction = "stop"
padel_2.score = 0

# Create the ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()
ball.goto(0, 0)
# Ball.x will be random, ball.y will be a number so the speed of the ball overall is always 15. The ball.y direction is chosen randomly
ball_rand_values = set_random_ball_speed()
ball.x = ball_rand_values[0]
ball.y = ball_rand_values[1]


# Pen
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("black")
pen.penup()
pen.hideturtle()
pen.goto(0, 360)
pen.write("Player 1: 0                 Player 2: 0", align="center", font=("Arial", 24, "normal"))
# Keyboard bindings
vw.listen()
vw.onkey(padel_1_go_up, "w")
vw.onkey(padel_1_go_down, "s")
vw.onkey(padel_2_go_up, "Up")
vw.onkey(padel_2_go_down, "Down")


while True:
    vw.update()

    # Check if the padel touches the border of the screen. If yes it stops
    if padel_1.ycor() < -330:
        if padel_1.direction == "down":
            padel_1.direction = "stop"
    elif padel_1.ycor() > 330:
        if padel_1.direction == "up":
            padel_1.direction = "stop"
    if padel_2.ycor() < -330:
        if padel_2.direction == "down":
            padel_2.direction = "stop"
    elif padel_2.ycor() > 330:
        if padel_2.direction == "up":
            padel_2.direction = "stop"

    # Check for a collision with first padel
    if -340 > ball.xcor() > -360 and padel_1.ycor() + 60 > ball.ycor() > padel_1.ycor() - 60:
        ball.x = abs(ball.x)
    # Check for a collision with the second padel
    if 340 < ball.xcor() < 360 and padel_2.ycor() + 60 > ball.ycor() > padel_2.ycor() - 60:
        ball.x = -ball.x

    # Check for a collision with upper and lower borders
    if ball.ycor() > 390:
        ball.y = -ball.y
    elif ball.ycor() < -390:
        ball.y = abs(ball.y)

    # Check if the ball touches the side borders - it means that one team wins
    if ball.xcor() < -390:
        padel_2.score += 1
        reset()
    elif ball.xcor() > 390:
        padel_1.score += 1
        reset()



    move_padel_1()
    move_padel_2()
    move_ball(ball.x, ball.y)
    delay *= 0.999
    time.sleep(delay)



vw.mainloop()

