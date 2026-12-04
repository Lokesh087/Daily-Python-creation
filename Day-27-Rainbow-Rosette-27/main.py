import turtle
screen = turtle.Screen()
screen.setup(650, 580)
screen.bgcolor("#171323")
screen.title("Rainbow Rosette 27")
pen = turtle.Turtle()
pen.speed(0)
pen.pensize(2)
colors = ["#b2f7ef", "#f4a261", "#ffb347"]
for i in range(19):
    pen.pencolor(colors[i % 3])
    pen.circle(72, 120)
    pen.left(18)
pen.hideturtle()
turtle.done()
