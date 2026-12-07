import turtle

# Create turtle object
t = turtle.Turtle()
t.speed(3)
t.pensize(2)
t.color("black")  # Or choose any color you prefer

side_length = 80

# A hexagon has 6 sides and 6 turns of 60 degrees
for _ in range(6):
  t.forward(side_length)
  t.left(60)

turtle.done()