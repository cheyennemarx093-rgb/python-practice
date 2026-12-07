import turtle

t = turtle.Turtle()
t.speed(3)

# 1. Sides of the right triangle (using Pythagorean theorem: 60^2 + 60^2 = 85^2)
side = 60
hypotenuse = 85


for col in ["green", "red", "orange", "purple"]:
    t.color(col)
    
    # Draw the right triangle
    t.forward(side)
    t.left(90)
    t.forward(side)
    t.left(135)
    t.forward(hypotenuse)
    
    # Shift up and to the left for the next triangle without drawing lines
    t.penup()
    t.left(135)       # Face up-left along the hypotenuse angle
    t.forward(20)     # Step forward to the new position
    t.setheading(0)   # Face straight right (East) again
    t.pendown()

turtle.done()