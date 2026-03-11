import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("lightblue")

# Create the turtle
artist = turtle.Turtle()
artist.speed(3)

# Function to draw Homer's head (circle shape)
def draw_head():
    artist.penup()
    artist.goto(0, -100)  # Starting point
    artist.pendown()
    artist.color("yellow")
    artist.begin_fill()
    artist.circle(100)
    artist.end_fill()

# Function to draw the eyes
def draw_eyes():
    # Left Eye
    artist.penup()
    artist.goto(-35, 30)
    artist.pendown()
    artist.color("white")
    artist.begin_fill()
    artist.circle(15)
    artist.end_fill()

    # Right Eye
    artist.penup()
    artist.goto(35, 30)
    artist.pendown()
    artist.color("white")
    artist.begin_fill()
    artist.circle(15)
    artist.end_fill()

    # Pupils
    artist.penup()
    artist.goto(-35, 40)
    artist.pendown()
    artist.color("black")
    artist.begin_fill()
    artist.circle(5)
    artist.end_fill()

    artist.penup()
    artist.goto(35, 40)
    artist.pendown()
    artist.color("black")
    artist.begin_fill()
    artist.circle(5)
    artist.end_fill()

# Function to draw the nose
def draw_nose():
    artist.penup()
    artist.goto(0, 20)
    artist.pendown()
    artist.setheading(0)
    artist.color("orange")
    artist.goto(0, 10)

# Function to draw the mouth (smile)
def draw_mouth():
    artist.penup()
    artist.goto(-35, -10)
    artist.pendown()
    artist.setheading(-60)
    artist.circle(35, 120)  # Draws a smile

# Function to draw the ears
def draw_ears():
    # Left Ear
    artist.penup()
    artist.goto(-80, 50)
    artist.pendown()
    artist.setheading(90)
    artist.circle(20, 180)  # Draws the left ear

    # Right Ear
    artist.penup()
    artist.goto(80, 50)
    artist.pendown()
    artist.setheading(90)
    artist.circle(-20, 180)  # Draws the right ear

# Function to draw the hair
def draw_hair():
    artist.penup()
    artist.goto(-60, 100)
    artist.pendown()
    artist.setheading(0)
    artist.color("black")
    artist.width(5)
    
    # Draw 3 spikes of hair
    artist.goto(-40, 130)
    artist.penup()
    artist.goto(-60, 100)
    artist.pendown()
    artist.goto(-80, 130)
    artist.penup()
    artist.goto(-60, 100)
    artist.pendown()
    artist.goto(-100, 130)

# Draw the character
draw_head()
draw_eyes()
draw_nose()
draw_mouth()
draw_ears()
draw_hair()

# Hide the turtle
artist.hideturtle()

# Keep the window open
turtle.done()