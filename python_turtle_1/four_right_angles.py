import turtle
import math

t = turtle.Turtle()

leg = 100
hyp = math.sqrt(leg**2 + leg**2)

t.color("green")
t.forward(leg)
t.left(90)
t.forward(leg)
t.left(135)
t.forward(hyp)
t.left(135)

x = 0
y = 0
for colour in ["red", "orange", "purple"]:
    x = x - 25
    y = y + 25
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(colour)
    t.forward(leg)
    t.left(90)
    t.forward(leg)
    t.left(135)
    t.forward(hyp)
    t.left(135)

turtle.done()
