import turtle
screen = turtle.Screen()
screen.setup(650, 580)
screen.bgcolor("#111827")
screen.title("Layered Geometry 34")
pen = turtle.Turtle()
pen.speed(0)
pen.pensize(2)
sides = 7
for layer in range(20):
    pen.pencolor(["#cdb4db", "#ff5c8a", "#7bdff2"][layer % 3])
    for _ in range(sides):
        pen.forward(109 + layer * 3)
        pen.left(360 / sides)
    pen.left(18)
pen.hideturtle()
turtle.done()
