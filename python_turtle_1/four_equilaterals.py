import turtle

t = turtle.Turtle()
t.color("blue")

for size in [100, 125, 150, 175]:
    for i in range(3):
        t.forward(size)
        t.left(120)

turtle.done()
