import turtle
wn = turtle.Screen()

def drawSun():
    turtle.penup()
    turtle.goto(-150, 150)
    turtle.pendown()
    turtle.begin_fill()
    turtle.color("yellow")
    turtle.circle(50)
    turtle.end_fill()

def drawMountain(x, y):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.begin_fill()
    turtle.color("grey")
    turtle.goto(x+75, y+150)
    turtle.goto(x+150, y)
    turtle.end_fill()

def drawLand():
    turtle.penup()
    turtle.goto(-300, -150)
    turtle.pendown()
    turtle.begin_fill()
    turtle.color("green")
    turtle.goto(300, -150)
    turtle.goto(300, -300)
    turtle.goto(-300, -300)
    turtle.goto(-300, -150)
    turtle.end_fill()

def drawRiver():
    turtle.penup()
    turtle.goto(-200, -150)
    turtle.pendown()
    turtle.color("blue")
    turtle.begin_fill()
    turtle.goto(0, 0)
    turtle.goto(200, -150)
    turtle.goto(200, -300)
    turtle.goto(-200, -300)
    turtle.goto(-200, -150)
    turtle.end_fill()

def drawBridge():
    turtle.penup()
    turtle.goto(-50, -150)
    turtle.pendown()
    turtle.color("brown")
    turtle.goto(-50, -100)
    turtle.goto(50, -100)
    turtle.goto(50, -150)

def drawTree(x, y):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.color("brown")
    turtle.begin_fill()
    turtle.goto(x+25, y)
    turtle.goto(x+25, y+100)
    turtle.goto(x, y+100)
    turtle.goto(x, y)
    turtle.end_fill()

    turtle.color("green")
    turtle.begin_fill()
    turtle.goto(x-50, y+100)
    turtle.goto(x+75, y+100)
    turtle.goto(x+25, y+150)
    turtle.goto(x-25, y+150)
    turtle.goto(x-75, y+100)
    turtle.goto(x-50, y+100)
    turtle.end_fill()

def drawBird(x, y):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.color("black")
    turtle.begin_fill()
    turtle.circle(10)
    turtle.end_fill()

    turtle.penup()
    turtle.goto(x-5, y+10)
    turtle.pendown()
    turtle.color("white")
    turtle.begin_fill()
    turtle.circle(5)
    turtle.end_fill()

def drawBirds():
    for i in range(2):
        drawBird(-200 + i*400, 200 - i*100)

def drawMountainPattern():
    turtle.penup()
    turtle.goto(-300, 150)
    turtle.pendown()
    for i in range(15):
        turtle.goto(-300+i*40, 150-10*(i%2))

def drawTreePattern():
    for i in range(10):
        drawTree(-200+i*50, -150)

def mainDraw():
    turtle.speed(0)
    drawSun()
    drawMountain(-250, 50)
    drawMountain(50, 75)
    drawLand()
    drawBirds()
    drawMountainPattern()
    drawTreePattern()
    drawRiver()
    drawBridge()
    drawTree(150, -150)
    

if __name__ == '__main__':
    mainDraw()

turtle.exitonclick()

