import turtle
screen = turtle.Screen()
screen.setup(650, 580)
screen.bgcolor("#171323")
screen.title("Rainbow Rosette 51")
pen = turtle.Turtle()
pen.speed(0)
pen.pensize(2)
colors = ["#b2f7ef", "#f4a261", "#ffb347"]
for i in range(23):
    pen.pencolor(colors[i % 3])
    pen.circle(61, 120)
    pen.left(15)
pen.hideturtle()
turtle.done()
