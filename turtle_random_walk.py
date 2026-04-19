from turtle import Turtle,Screen
import random

jin = Turtle()
colors = ["AntiqueWhite4","aqua","aquamarine3","bisque1","blue","BlueViolet","brown1","chartreuse3","chocolate2","crimson","DarkGoldenrod1","DarkOrange2","DarkOrchid3"]
directions = [0,90,180,270]
jin.pensize(15)
jin.speed("fastest")
jin.hideturtle()

for _ in range(200):
    jin.color(random.choice(colors))
    jin.forward(30)
    jin.setheading(random.choice(directions))

screen = Screen()
screen.exitonclick()