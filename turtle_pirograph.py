from turtle import Turtle,Screen
import random

jin = Turtle()
colors = ["AntiqueWhite4","aqua","aquamarine3","bisque1","blue","BlueViolet","brown1","chartreuse3","chocolate2","crimson","DarkGoldenrod1","DarkOrange2","DarkOrchid3"]
jin.speed("fastest")
jin.pensize(2)
jin.hideturtle()

for _ in range(100):
    jin.color(random.choice(colors))
    jin.circle(100)
    current_heading = jin.heading()
    jin.setheading(current_heading + 10)

screen = Screen()
screen.exitonclick()