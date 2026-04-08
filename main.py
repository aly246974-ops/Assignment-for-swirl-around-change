from turtle import *
turtle=Turtle()
screen=Screen()
score=0
turtle.speed(1000)
turtle.penup()
turtle.goto(0,200)
turtle.pendown()
def draw_circle():
    for i in range(360):
        turtle.forward(1)
        turtle.right(1)

draw_circle()
score+=1
print(score)
