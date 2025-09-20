import turtle

# Create a turtle object to draw with
my_turtle = turtle.Turtle()

# Set the drawing speed for faster results
my_turtle.speed(5)

# A square has 4 sides, so we loop 4 times
for _ in range(4):
    my_turtle.forward(100)  # Move the turtle forward by 100 pixels
    my_turtle.right(90)     # Turn the turtle right by 90 degrees

# Keep the window open so you can see the drawing
turtle.done()
