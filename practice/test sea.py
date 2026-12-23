import turtle

# Set up the screen
wn = turtle.Screen()
wn.setup(600, 600)
wn.bgcolor("#085078")  # Use a darker shade of blue

# Create a turtle object for drawing
t = turtle.Turtle()
t.speed(0)
t.hideturtle()  # Hide the turtle while drawing

# Define functions for drawing various shapes
def draw_circle(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()
    t.circle(size)
    t.end_fill()

def draw_triangle(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()
    for i in range(3):
        t.forward(size)
        t.left(120)
    t.end_fill()

def draw_rock(x, y, size):
    draw_circle(x, y, size, "#555555")  # Use a darker shade of gray
    draw_circle(x-size/3, y+size/3, size/2, "#777777")
    draw_circle(x+size/3, y-size/3, size/2, "#777777")

def draw_fish(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color)
    t.begin_fill()
    t.right(45)
    t.forward(size)
    t.right(90)
    t.circle(size/2, 180)
    t.right(90)
    t.forward(size)
    t.end_fill()
    t.left(45)

# Define functions for generating patterns using for loops
def draw_bubbles(x, y, size):
    for i in range(6):
        draw_circle(x+(i*size), y, size, "#ffffff")  # Use white for bubbles
        t.pensize(1)
        t.penup()
        t.goto(x+(i*size), y)
        t.pendown()
        t.color("#d1d9e1")  # Use a lighter shade of blue for bubble outlines
        t.circle(size)

def draw_seaweed(x, y, size):
    for i in range(4):
        draw_triangle(x, y+(i*size), size*(i+1), "#1e824c")  # Use a shade of green for seaweed
        draw_triangle(x-10, y+(i*size), size*(i+1), "#1e824c")
        t.pensize(i+1)  # Increase pen size for thicker seaweed stalks
        t.penup()
        t.goto(x, y+(i*size))
        t.pendown()
        t.color("#34495e")  # Use a darker shade of blue for seaweed stalks
        t.forward(15)

# Define the main function to call the other functions
def mainDraw():
    draw_rock(-200, -100, 100)
    draw_rock(150, -150, 75)
    draw_fish(-50, 0, 50, "#f7dc6f")  # Use a shade of yellow-orange for fish
    draw_fish(100, -50, 30, "#ff6347")  # Use a shade of red for fish
    draw_bubbles(-200, 200, 10)
    draw_bubbles(100, 250,20)
    draw_seaweed(-250, -200, 15)
    draw_seaweed(250, -200, 15)

if __name__ == '__main__':
    mainDraw()

wn.exitonclick()
