from turtle import Turtle, Screen
import random
jimmy = Turtle()

jimmy.shape("turtle")
colors = ["red", "green", "blue", "yellow", "cyan"]

def shape(sides):
    angle = 360 / sides
    for _ in range(sides):
        jimmy.forward(100)
        jimmy.right(angle)

for shape_sides in range(3,11):
    jimmy.color(random.choice(colors))
    shape(shape_sides)

screen = Screen()
screen.exitonclick()