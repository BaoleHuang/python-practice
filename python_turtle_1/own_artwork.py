import turtle

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)

colours = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(180):
    t.color(colours[i % 6])
    t.forward(i * 2)
    t.left(59)

t.hideturtle()
turtle.done()
