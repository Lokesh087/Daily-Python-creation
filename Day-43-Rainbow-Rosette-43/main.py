import turtle
screen = turtle.Screen()
screen.setup(650, 580)
screen.bgcolor("#171323")
screen.title("Rainbow Rosette 43")
pen = turtle.Turtle()
pen.speed(0)
pen.pensize(2)
colors = ["#ffb347", "#b2f7ef", "#f4a261"]
for i in range(15):
    pen.pencolor(colors[i % 3])
    pen.circle(53, 120)
    pen.left(24)
pen.hideturtle()
turtle.done()
