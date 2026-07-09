# ================================================
#  ACTIVITY - COLORFUL FLOWER
# ================================================

# PART 1 - IMPORT AND SCREEN SETUP
import turtle

screen = turtle.Screen()
screen.bgcolor("navy")
screen.title("Colorful Flower Art")

# PART 2 - CREATE TURTLE
pen = turtle.Turtle()
pen.speed("fastest")
pen.hideturtle()

# PART 3 - DRAW COLORFUL FLOWER PETALS
colors = ["red", "yellow", "cyan", "green", "magenta", "orange"]

for i in range(60):
    pen.color(colors[i % len(colors)])
    pen.width(2)
    pen.forward(120)
    pen.backward(120)
    pen.right(6)

# PART 4 - DRAW CENTER CIRCLE
pen.penup()
pen.goto(0, -25)
pen.pendown()

pen.color("gold", "yellow")
pen.begin_fill()
pen.circle(25)
pen.end_fill()

# PART 5 - DRAW OUTER SQUARE RING
pen.penup()
pen.goto(0, 0)
pen.pendown()

square_colors = ["white", "cyan", "lime", "pink"]

for i in range(30):
    pen.color(square_colors[i % len(square_colors)])
    for j in range(4):
        pen.forward(70)
        pen.right(90)
    pen.right(12)

# KEEP WINDOW OPEN
turtle.done()
