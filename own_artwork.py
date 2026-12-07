import turtle


t = turtle.Turtle()
t.speed(5)
t.pensize(5)
t.colour("purple")

side_length = 90
for _ in range(6):
    t.forward(side_length)
    t.left(40)
    
turtle.done()