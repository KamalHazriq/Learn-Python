'''
Created on March 2022 (rev. 2023)

@author: YOUR NAME HERE
'''

import turtle               # allows us to use the turtles library                                         
wn = turtle.Screen()        # creates a graphics window (canvas)
wn.title("Nature Scenery")  # set the window title
wn.bgcolor("skyblue")       # set the colour of background
                                           
def mountain(jane):     
    jane.penup()
    jane.setpos(-850, 0)
    jane.pendown()
    jane.fillcolor("brown")
    jane.begin_fill()
    for i in range(6):
        for i in range(3):
            jane.forward(300)
            jane.left(120)
        jane.penup()
        jane.forward(280)
        jane.pendown()
    jane.end_fill()

def sun(jane):
    jane.penup()
    jane.goto(0, 20)
    jane.pendown()
    jane.fillcolor("yellow")
    jane.begin_fill()
    jane.circle(100)
    jane.end_fill()

def water(jane, ponds):
    for x, y in ponds:
        jane.penup()
        jane.goto(x, y)
        jane.pendown()
        jane.color("blue")
        jane.begin_fill()
        jane.circle(150)
        jane.end_fill()

def pond(jane):
    water(jane, [(250, -320), (100, -380), (-50, -360)])
    #To create bushes near the pond
    leave(jane, [(-210, -400), (-160, -350), (-110, -400), (370, -390), (320, -340), (270, -390)]) 

def leave(jane, leaves):
    for x, y in leaves:
        jane.penup()
        jane.goto(x, y)
        jane.pendown()
        jane.color("green")
        jane.begin_fill()
        jane.circle(75)
        jane.end_fill()

def trunk(jane, trunks):
    for x, y in trunks:
        jane.penup()                   
        jane.goto(x, y)
        jane.pendown()
        jane.color("brown")
        jane.begin_fill()
        jane.forward(50)
        jane.right(90)
        jane.forward(150)
        jane.right(90)
        jane.forward(50)
        jane.right(90)
        jane.forward(150)
        jane.right(90)
        jane.end_fill()

def tree(jane):
    #first tree
    trunk(jane, [(530, -180)])
    leave(jane, [(550, -200), (500, -250), (600, -250)])
    #second tree
    trunk(jane, [(-570, -180)])
    leave(jane, [(-550, -200), (-500, -250), (-600, -250)])
    #third tree
    trunk(jane, [(-320, -90)])
    leave(jane, [(-290, -100), (-350, -150), (-250, -150)])
    
'''    
def tree(jane):
    #first tree
    jane.penup()                   
    jane.goto(530, -180)
    jane.pendown()
    jane.color("brown")
    jane.begin_fill()
    jane.forward(50)
    jane.right(90)
    jane.forward(150)
    jane.right(90)
    jane.forward(50)
    jane.right(90)
    jane.forward(150)
    jane.right(90)
    jane.end_fill()
    jane.penup()
    jane.goto(550, -200)
    jane.pendown()
    jane.color("green")
    jane.begin_fill()
    jane.circle(75)
    jane.end_fill()
    jane.penup()
    jane.goto(500, -250)
    jane.pendown()
    jane.color("green")
    jane.begin_fill()
    jane.circle(75)
    jane.end_fill()
    jane.penup()
    jane.goto(600, -250)
    jane.pendown()
    jane.color("green")
    jane.begin_fill()
    jane.circle(75)
    jane.end_fill()
    #second tree
    jane.penup()                    
    jane.goto(-570, -180)
    jane.pendown()
    jane.color("brown")
    jane.begin_fill()
    jane.forward(50)
    jane.right(90)
    jane.forward(150)
    jane.right(90)
    jane.forward(50)
    jane.right(90)
    jane.forward(150)
    jane.right(90)
    jane.end_fill()
    jane.penup()
    jane.goto(-550, -200)
    jane.pendown()
    jane.color("green")
    jane.begin_fill()
    jane.circle(75)
    jane.end_fill()
    jane.penup()
    jane.goto(-500, -250)
    jane.pendown()
    jane.color("green")
    jane.begin_fill()
    jane.circle(75)
    jane.end_fill()
    jane.penup()
    jane.goto(-600, -250)
    jane.pendown()
    jane.color("green")
    jane.begin_fill()
    jane.circle(75)
    jane.end_fill()
    #third tree
    jane.penup()                    
    jane.goto(-320, -90)
    jane.pendown()
    jane.color("brown")
    jane.begin_fill()
    jane.forward(50)
    jane.right(90)
    jane.forward(150)
    jane.right(90)
    jane.forward(50)
    jane.right(90)
    jane.forward(150)
    jane.right(90)
    jane.end_fill()
    jane.penup()
    jane.goto(-290, -100)
    jane.pendown()
    jane.color("green")
    jane.begin_fill()
    jane.circle(75)
    jane.end_fill()
    jane.penup()
    jane.goto(-350, -150)
    jane.pendown()
    jane.color("green")
    jane.begin_fill()
    jane.circle(75)
    jane.end_fill()
    jane.penup()
    jane.goto(-250, -150)
    jane.pendown()
    jane.color("green")
    jane.begin_fill()
    jane.circle(75)
    jane.end_fill()
'''
def land(jane):
    jane.penup()
    jane.goto(-850, 0)
    jane.pendown()
    jane.color("light green")
    jane.begin_fill()
    jane.forward(1800)
    jane.right(90)
    jane.forward(500)
    jane.right(90)
    jane.forward(1800)
    jane.right(90)
    jane.forward(500)
    jane.right(90)
    jane.end_fill()

def clouds(jane, eachclouds):
    for x, y in eachclouds:
        jane.penup()
        jane.goto(x, y)
        jane.pendown()
        jane.color("white")
        jane.begin_fill()
        jane.circle(50)
        jane.end_fill()

def cloud(jane):
    clouds(jane, [(400, 300), (450, 300), (500, 300), (0, 300), (50, 300), (100, 300), (-400, 300), (-450, 300), (-500, 300)])
    
def mainDraw():
    jane = turtle.Turtle()
    jane.speed(0)
    sun(jane)
    mountain(jane)
    #clouds = [(400, 300), (450, 300), (500, 300), (0, 300), (50, 300), (100, 300), (-400, 300), (-450, 300), (-500, 300)]
    cloud(jane)
    land(jane)
    #ponds = [(250, -320), (100, -380), (-50, -360)]
    pond(jane)
    tree(jane)
 
if __name__ == '__main__':
    mainDraw() 

wn.exitonclick()
